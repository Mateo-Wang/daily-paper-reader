"""Agent-led multi-source research -> Codex subscription -> Docsify -> Git.

Run with --publish only in the explicitly configured personal runtime branch.
The legacy API/Supabase pipeline is not invoked by this entry point.
"""
from __future__ import annotations

import argparse
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
import fcntl
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
from typing import Any
import xml.etree.ElementTree as ET
from zoneinfo import ZoneInfo

import fitz
import requests
import yaml

from codex_client import CodexClient, CodexError, atomic_json
from paper_analysis_prompt import ANALYSIS_INSTRUCTIONS, is_current_analysis_format

ROOT = Path(__file__).resolve().parents[1]
ZONE = ZoneInfo("Asia/Shanghai")
NS = {"a": "http://www.w3.org/2005/Atom", "o": "http://a9.com/-/spec/opensearch/1.1/"}
ARXIV = "https://export.arxiv.org/api/query"
STATE_PATH = Path("archive/codex_daily/state.json")
DEFAULT_REPO = "https://github.com/Mateo-Wang/daily-paper-reader.git"
TRAILERS = ("Co-Authored-By: lilmortyj <781113402@qq.com>\n"
            "Co-Authored-By: xixi <3495302215@qq.com>\n"
            "Co-Authored-By: wy <345619498@qq.com>")


def object_schema(properties: dict) -> dict:
    return {"type": "object", "properties": properties,
            "required": list(properties), "additionalProperties": False}


RANK_SCHEMA = object_schema({"papers": {"type": "array", "items": object_schema({
    "id": {"type": "string"}, "score": {"type": "number"},
    "tags": {"type": "array", "items": {"type": "string"}},
    "reason": {"type": "string"},
})}})
PAPER_TRACK_TAGS = ("Autonomous Driving", "Embodied Robotics", "General / Foundation")
PAPER_THEME_TAGS = (
    "VLA & Architecture", "3D & Localization", "Action & Real-Time",
    "Reasoning & Causality", "World Models & WAM", "Memory & TTT",
    "Agentic Policy", "Data & Scaling", "RL & Reward", "Closed-Loop Sim", "Benchmark & Eval",
)
PUBLIC_PAPER_TAGS = PAPER_TRACK_TAGS + PAPER_THEME_TAGS


def normalize_public_tags(value: Any) -> list[str]:
    if not isinstance(value, (list, tuple)):
        value = []
    allowed = set(PUBLIC_PAPER_TAGS)
    requested: list[str] = []
    for item in value:
        tag = str(item).strip()
        if tag in allowed and tag not in requested:
            requested.append(tag)
    if not requested:
        return []
    track = next((tag for tag in requested if tag in PAPER_TRACK_TAGS), "General / Foundation")
    themes = [tag for tag in requested if tag in PAPER_THEME_TAGS][:2]
    return [track, *themes] if themes else []


ANALYSIS_SCHEMA = object_schema({
    **{key: {"type": "string"} for key in (
        "title_zh", "abstract_zh", "tldr", "detailed_markdown", "code_status", "code_url")},
    "affiliations": {"type": "array", "items": {"type": "string"}},
    "display_tags": {"type": "array", "items": {"type": "string", "enum": list(PUBLIC_PAPER_TAGS)}},
})


def normalize_affiliations(value: Any) -> list[str]:
    if isinstance(value, str):
        items = re.split(r"[;；\n]+", value)
    elif isinstance(value, (list, tuple)):
        items = [str(item) for item in value]
    else:
        return []
    result: list[str] = []
    seen: set[str] = set()
    for raw in items:
        cleaned = re.sub(r"^[\d*†‡§¶#\s.,:：-]+", "", raw.strip()).strip()
        cleaned = re.sub(r"\s+", " ", cleaned)
        if not cleaned or cleaned.lower() in ("unknown", "n/a", "none", "未说明", "未知"):
            continue
        key = cleaned.lower()
        if key not in seen:
            seen.add(key)
            result.append(cleaned)
    return result
BRIEF_SCHEMA = object_schema({"summary": {"type": "string"}})


def read_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    # A damaged checkpoint must not silently reset deduplication or the retrieval cursor.
    return json.loads(path.read_text(encoding="utf-8"))


def identity(value: str) -> str:
    if re.fullmatch(r"web-[a-f0-9]{16}", value):
        return value
    match = re.search(r"\d{4}\.\d{4,5}(?:v\d+)?", value)
    if not match:
        raise ValueError(f"无效的现代 arXiv ID：{value}")
    return match.group()


def base_id(value: str) -> str:
    return re.sub(r"v\d+$", "", identity(value))


def parse_feed(content: str) -> tuple[list[dict], int]:
    root = ET.fromstring(content)
    total = root.findtext("o:totalResults", default="0", namespaces=NS)
    papers = []
    for entry in root.findall("a:entry", NS):
        url = entry.findtext("a:id", default="", namespaces=NS)
        if "/api/errors" in url:
            raise RuntimeError(entry.findtext("a:summary", default="arXiv API error", namespaces=NS))
        pid = identity(url)
        papers.append({
            "id": pid, "title": " ".join(entry.findtext("a:title", "", NS).split()),
            "abstract": " ".join(entry.findtext("a:summary", "", NS).split()),
            "published": entry.findtext("a:published", "", NS),
            "updated": entry.findtext("a:updated", "", NS),
            "authors": [a.findtext("a:name", "", NS) for a in entry.findall("a:author", NS)],
            "categories": [c.get("term") for c in entry.findall("a:category", NS)],
            "pdf_url": f"https://arxiv.org/pdf/{pid}",
            "url": f"https://arxiv.org/abs/{pid}", "source": "arxiv",
        })
    return papers, int(total)


class ArxivSource:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers["User-Agent"] = "DailyPaperReader-Codex/1.0 (personal research reader)"
        self.last_request = 0.0

    def get(self, url: str, *, params: dict | None = None) -> requests.Response:
        for attempt in range(3):
            pause = max(0.0, 3.1 - (time.monotonic() - self.last_request))
            if pause:
                time.sleep(pause)
            self.last_request = time.monotonic()
            try:
                response = self.session.get(url, params=params, timeout=(15, 90))
                response.raise_for_status()
                return response
            except requests.RequestException:
                if attempt == 2:
                    raise
                time.sleep(3 * (attempt + 1))
        raise AssertionError("unreachable")

    def search(self, query: str, start: datetime, end: datetime, limit: int = 1000) -> list[dict]:
        window = f"lastUpdatedDate:[{start:%Y%m%d%H%M} TO {end:%Y%m%d%H%M}]"
        results: dict[str, dict] = {}
        for offset in range(0, limit, 100):
            response = self.get(ARXIV, params={"search_query": f"({query}) AND {window}",
                "start": offset, "max_results": 100, "sortBy": "lastUpdatedDate", "sortOrder": "descending"})
            page, total = parse_feed(response.text)
            if total > limit:
                raise RuntimeError(f"检索命中 {total} 篇，超过单方向 {limit} 篇上限；请收窄关键词或日期后重跑。")
            for paper in page:
                results[paper["id"]] = paper
            if offset + len(page) >= total:
                break
            if not page:
                raise RuntimeError("arXiv 分页提前为空，检索游标未推进。")
        return list(results.values())


def profiles(config: dict) -> list[dict]:
    result = []
    for profile in (config.get("subscriptions") or {}).get("intent_profiles", []):
        if not profile.get("enabled", True):
            continue
        if "arxiv" not in profile.get("paper_sources", ["arxiv"]):
            continue
        words = [str(k.get("keyword") or "").strip() for k in profile.get("keywords", [])]
        words = list(dict.fromkeys(w for w in words if w))
        if not words:
            raise ValueError(f"订阅 {profile.get('tag')} 缺少关键词，不能构造 arXiv 检索。")
        for word in words:
            if not re.fullmatch(r"[\w .+:/-]+", word):
                raise ValueError(f"订阅关键词包含不支持的查询符号：{word}")
        # Title/abstract matching avoids irrelevant references-only matches.
        query = " OR ".join(f'(ti:"{w}" OR abs:"{w}")' for w in words)
        result.append({"tag": profile["tag"], "description": profile.get("description", ""),
                       "query": query})
    if not result:
        raise ValueError("没有启用的 arXiv 订阅。")
    return result


def document_seen(root: Path) -> set[str]:
    seen = set()
    for path in (root / "docs").glob("**/*.md"):
        if re.match(r"web-[a-f0-9]{16}-", path.name):
            seen.add(path.name[:20])
        elif re.match(r"\d{4}\.\d{4,5}(?:v\d+)?-", path.name):
            seen.add(identity(path.name))
    return seen


def deduplicate(papers: list[dict], seen: set[str]) -> list[dict]:
    # Keep only the newest version in each candidate pool; already read versions stay read.
    by_base: dict[str, dict] = {}
    by_title: dict[str, str] = {}
    seen_version: dict[str, int] = {}
    for pid in seen:
        version = re.search(r"v(\d+)$", pid)
        seen_version[base_id(pid)] = max(seen_version.get(base_id(pid), 0), int(version[1]) if version else 1)
    for paper in papers:
        pid = paper["id"]
        title = re.sub(r"[^\w]", "", paper.get("title", "").lower())
        version = re.search(r"v(\d+)$", pid)
        number = int(version[1]) if version else 1
        version_known = bool(version) or pid.startswith("web-") or paper.get("primary_verified", False)
        if version_known and number <= seen_version.get(base_id(pid), 0):
            continue
        old = by_base.get(base_id(pid))
        if not old and title and title in by_title:
            old = by_base[by_title[title]]
            # A primary paper ID wins over an institution/project URL for the same work.
            if not pid.startswith("web-") or old["id"].startswith("web-"):
                by_base.pop(base_id(old["id"]), None)
            else:
                old["discovery_urls"] = list(dict.fromkeys(old.get("discovery_urls", []) + paper.get("discovery_urls", []) + [paper.get("url", "")]))
                continue
        old_version = re.search(r"v(\d+)$", old["id"]) if old else None
        if old and old_version and int(old_version[1]) > number:
            continue
        if old:
            # Keep the fresher candidate's values, while carrying durable URLs and
            # any verified fields that the new discovery did not provide.
            merged = dict(paper)
            for key, value in old.items():
                if merged.get(key) in (None, "", [], {}):
                    merged[key] = value
            merged["matched_tags"] = sorted(set(old.get("matched_tags", [])) | set(paper.get("matched_tags", [])))
            merged["discovery_urls"] = list(dict.fromkeys(old.get("discovery_urls", []) + paper.get("discovery_urls", [])))
            merged["artifact_urls"] = list(dict.fromkeys(old.get("artifact_urls", []) + paper.get("artifact_urls", [])))
            paper = merged
        by_base[base_id(pid)] = paper
        if title:
            by_title[title] = base_id(pid)
    return sorted(by_base.values(), key=lambda p: (p["updated"], p["id"]), reverse=True)


def rank_papers(client: CodexClient, papers: list[dict], interests: list[dict]) -> list[dict]:
    ranked = []
    allowed_tags = {p["tag"] for p in interests}
    for offset in range(0, len(papers), 30):
        batch = papers[offset:offset + 30]
        output = client.structured(
            "按研究方向评估以下论文的相关性与阅读价值，0-10 分。只根据标题和摘要筛选，"
            "不能宣称已验证全文结果。每篇必须返回一次且仅一次，id 原样保留；tags 只能从订阅 tag 选择，"
            "不要添加 query: 前缀。reason 用一句具体中文解释相关性；无关论文给低分，不要为了凑数推荐。",
            {"interests": [{"tag": p["tag"], "description": p["description"]} for p in interests],
             "papers": batch}, RANK_SCHEMA)
        source = {p["id"]: p for p in batch}
        returned = [p["id"] for p in output["papers"]]
        if set(returned) != set(source) or len(returned) != len(source):
            raise CodexError("筛选结果漏项、重复或包含未知 ID，未推进检索游标。")
        for decision in output["papers"]:
            if not 0 <= decision["score"] <= 10 or not set(decision["tags"]) <= allowed_tags:
                raise CodexError("筛选返回的分数或订阅标签无效。")
            if decision["score"] >= 7 and not decision["tags"]:
                raise CodexError("相关论文缺少订阅标签。")
            ranked.append(dict(source[decision["id"]], llm_score=decision["score"],
                llm_tags=[f"query:{tag}" for tag in decision["tags"]],
                canonical_evidence=decision["reason"], selection_source="codex_arxiv"))
    return sorted(ranked, key=lambda p: (p["llm_score"], p["updated"], p["id"]), reverse=True)


def full_text(source: ArxivSource, paper: dict, cache_dir: Path, max_chars: int = 160_000) -> dict:
    """下载 PDF 并直接在内存中提取正文，不把原始 PDF 文件持久化保存到仓库或本地目录。"""
    pdf = cache_dir / f"{paper['id']}.pdf"
    try:
        if pdf.exists():
            raw_bytes = pdf.read_bytes()
        else:
            response = source.get(paper["pdf_url"])
            raw_bytes = response.content
        if not raw_bytes.startswith(b"%PDF"):
            raise ValueError("响应不是 PDF")
        with fitz.open(stream=raw_bytes, filetype="pdf") as document:
            if document.is_encrypted or not document.page_count:
                raise ValueError("PDF 无可读页面")
            pages = [f"\n[PDF page {i + 1}]\n{page.get_text()}" for i, page in enumerate(document)]
        text = "\n".join(pages)
        if len(re.sub(r"\s", "", text)) < 1000:
            raise ValueError("可提取正文不足，不能视为已获取全文")
        return {"level": "full_text" if len(text) <= max_chars else "partial_full_text",
                "text": text[:max_chars], "complete_text": text, "error": "",
                "pages": len(pages), "total_chars": len(text), "supplied_chars": min(len(text), max_chars)}
    except (requests.RequestException, ValueError, RuntimeError) as exc:
        return {"level": "abstract_only", "text": paper["abstract"], "complete_text": "",
                "error": str(exc), "pages": 0, "total_chars": 0, "supplied_chars": len(paper["abstract"])}
    finally:
        pdf.unlink(missing_ok=True)


def analyze(client: CodexClient, paper: dict, evidence: dict) -> dict:
    metadata = {key: paper[key] for key in ("id", "title", "abstract", "authors", "published", "url", "pdf_url")}
    if paper.get("affiliations"):
        metadata["affiliations"] = normalize_affiliations(paper.get("affiliations"))
    for field in ("artifact_urls", "discovery_urls", "updated", "reported_source_date"):
        if paper.get(field):
            metadata[field] = paper[field]
    return client.structured(
        ANALYSIS_INSTRUCTIONS,
        {"metadata": metadata, "work_type": paper.get("work_type", "paper"),
         "recommendation_reason": paper.get("canonical_evidence", ""),
         "transferable_mechanism": paper.get("transferable_mechanism", ""),
         "experiment_idea": paper.get("experiment_idea", ""),
         "research_role": paper.get("research_role", "core"),
         "evidence_level": evidence["level"], "pdf_pages": evidence["pages"],
         "source_text": evidence["text"]}, ANALYSIS_SCHEMA)


def load_renderer(root: Path):
    # Only reuse formatting/index functions; never invoke the legacy DeepSeek client.
    sys.path.insert(0, str(root / "src"))
    keys = ("DEEPSEEK_API_KEY", "SUMMARY_API_KEY")
    saved = {key: os.environ.pop(key) for key in keys if key in os.environ}
    try:
        spec = importlib.util.spec_from_file_location("codex_docs_renderer", root / "src/6.generate_docs.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        module.LLM_CLIENT = None
    finally:
        os.environ.update(saved)
    return module


def final_analysis_markdown(
    analysis: dict, paper_id: str, abstract_en: str, evidence_notice: str = ""
) -> str:
    detailed = str(analysis.get("detailed_markdown") or "").strip()
    if not is_current_analysis_format(detailed):
        raise ValueError(f"论文解读未严格按六节格式生成：{paper_id}")
    first_section = detailed.find("## 一、中英文摘要")
    section_two = re.search(r"(?m)^## 二、研究动机\s*$", detailed)
    if first_section < 0 or not section_two:
        raise ValueError(f"论文解读缺少固定章节：{paper_id}")
    abstract_zh = str(analysis.get("abstract_zh") or "").strip()
    if not abstract_zh or not abstract_en.strip():
        raise ValueError(f"中英文摘要缺失，不能写入论文卡片：{paper_id}")
    abstract_section = (
        "## 一、中英文摘要\n\n### 中文摘要\n\n" + abstract_zh
        + "\n\n### English Abstract\n\n" + abstract_en.strip()
    )
    preface = detailed[:first_section].strip() or evidence_notice.strip()
    prefix = f"{preface}\n\n" if preface else ""
    return prefix + abstract_section + "\n\n" + detailed[section_two.start():].rstrip() + "\n"


def write_paper(renderer, root: Path, day: str, paper: dict, analysis: dict, evidence: dict,
                existing_record: dict | None = None) -> dict:
    affiliations = (
        normalize_affiliations(analysis.get("affiliations"))
        or normalize_affiliations(paper.get("affiliations"))
    )
    paper = dict(paper, llm_tldr_cn=analysis["tldr"], affiliations=affiliations,
                 code_status=str(analysis.get("code_status") or "论文未说明").strip(),
                 code_url=str(analysis.get("code_url") or "").strip(),
                 display_tags=(normalize_public_tags(analysis.get("display_tags"))
                               or renderer.public_display_tags(paper.get("llm_tags") or [])))
    if not str(paper.get("pdf_url") or "").strip():
        pid = str(paper.get("id") or "").strip()
        if re.fullmatch(r"\d{4}\.\d{4,5}(?:v\d+)?", pid):
            paper["pdf_url"] = f"https://arxiv.org/pdf/{pid}.pdf"
    evidence_notices = {
        "partial_full_text": "阅读依据：论文部分全文，受输入长度限制。",
        "abstract_only": "阅读依据：仅获得论文摘要，未获得正文。",
        "technical_article": "阅读依据：机构技术文章/报告正文，不是论文 PDF。",
        "partial_article": "阅读依据：机构技术文章/报告的部分正文。",
        "source_summary": "阅读依据：仅获得来源摘要，未获得论文正文。",
    }
    paper["evidence_notice"] = evidence_notices.get(evidence["level"], "")
    title_slug = renderer.slugify(paper["title"])[:100].rstrip("-")
    relative = (Path(existing_record["paths"][0]) if existing_record and existing_record.get("paths")
                else Path("docs") / day[:6] / day[6:] / f"{paper['id']}-{title_slug}.md")
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    route = relative.relative_to("docs").with_suffix("").as_posix()
    section = "deep" if evidence["level"] == "full_text" else "quick"
    content = renderer.build_markdown_content(
        paper, section, analysis["title_zh"], analysis["abstract_zh"],
        [f"paper:{tag}" for tag in paper["display_tags"]], include_abstracts=False,
    )
    provenance = {"paper_id": paper["id"], "analysis_backend": "codex_subscription",
                  "evidence_level": evidence["level"], "source_url": paper["url"],
                  "retrieved_at": datetime.now(timezone.utc).isoformat(),
                  "pdf_pages": evidence["pages"], "supplied_chars": evidence["supplied_chars"],
                  "total_chars": evidence["total_chars"]}
    provenance.update({"work_type": paper.get("work_type", "paper"),
                       "research_role": paper.get("research_role", "core"),
                       "recommendation": paper.get("recommendation", "legacy_selected"),
                       "intake_tier": paper.get("intake_tier", "regular_intake"),
                       "priority_rank": paper.get("priority_rank"),
                       "score_components": paper.get("score_components", {}),
                       "research_axes": paper.get("llm_tags", []),
                       "discovery_urls_json": json.dumps(paper.get("discovery_urls", [paper["url"]]), ensure_ascii=False)})
    if existing_record:
        provenance.update({"lifecycle_updated_at": datetime.now(ZoneInfo("Asia/Shanghai")).isoformat(),
                           "lifecycle_update_reason": paper.get("_lifecycle_update_reason", "verified paper progress"),
                           "previous_paper_id": existing_record.get("paper", {}).get("id", "")})
    for key, value in provenance.items():
        content, _ = renderer.upsert_front_matter_field(content, key, json.dumps(value, ensure_ascii=False))
    content += "\n\n" + final_analysis_markdown(
        analysis, paper["id"],
        str(paper.get("abstract") or "arXiv did not provide an abstract for this paper."),
        str(paper.get("evidence_notice") or ""),
    )
    path.write_text(content, encoding="utf-8")
    # 不再把原始 PDF 提取的 .txt 全文存入 docs/，仅保留精读 .md 笔记与 PDF 链接，大幅控制仓库体积。
    section = "deep" if evidence["level"] == "full_text" else "quick"
    sidebar_summary = str(
        paper.get("sidebar_summary")
        or analysis.get("sidebar_summary")
        or analysis.get("tldr")
        or paper.get("canonical_evidence")
        or ""
    ).strip()
    entry = {"paper_id": paper["id"], "route": route, "title": paper["title"],
             "section": section, "tags": [{"kind": "paper", "label": t} for t in paper["display_tags"]],
             "score": paper["llm_score"], "evidence": sidebar_summary,
             "intake_tier": paper.get("intake_tier", "regular_intake"),
             "priority_rank": paper.get("priority_rank")}
    return {"paper": {k: v for k, v in paper.items() if not k.startswith("_")}, "entry": entry,
            "provenance": provenance, "analysis": analysis,
            "paths": [str(relative)]}


def render_daily(renderer, root: Path, day: str, records: list[dict], client: CodexClient,
                 fallback_summary: str | None = None) -> list[str]:
    from daily_report_state import load_daily_state, merge_daily_state, save_daily_state, entries_from_state
    docs = root / "docs"
    state_file = docs / day[:6] / day[6:] / "_daily_state.json"
    existing = load_daily_state(str(state_file)) if state_file.exists() else {}
    run_papers = {"deep": [], "quick": []}
    for record in records:
        run_papers[record["entry"]["section"]].append(record["entry"])
    generated = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    state = merge_daily_state(existing, day, run_papers, generated, True, renderer.format_date_str(day))
    save_daily_state(str(state_file), state)
    deep, quick, evidence = entries_from_state(state)
    items = []
    # Rebuild the brief from the entire accumulated day, including earlier partial runs.
    for section, entries in (("deep", deep), ("quick", quick)):
        for route, title, tags in entries:
            text = (docs / f"{route}.md").read_text(encoding="utf-8")
            meta = renderer._parse_front_matter(text)
            items.append({"title": title, "section": section, "tldr": meta.get("tldr", ""),
                          "evidence_level": meta.get("evidence_level", "legacy")})
    summary = fallback_summary or (client.structured(
        "站在全局研究视角，基于今天累计收录的全部论文用中文写 2-3 段精炼自然段，"
        "全局梳理今天这些工作共同关注的核心研究问题、主要技术主线与跨篇路线对照，帮读者快速看懂全天研究全景；"
        "严禁提及抓取篇数、初筛淘汰/删除数量、脚本名或打分闸门/中位数等流水线工程细节，不夸大证据，不添加输入未提供的结论。",
        {"date": day, "papers": items}, BRIEF_SCHEMA)["summary"] if items else "今日暂无新收录的相关研究论文。")
    common = dict(docs_dir=str(docs), date_str=day, date_label=renderer.format_date_str(day),
                  deep_entries=deep, quick_entries=quick, recommend_exists=True,
                  run_count=state["run_count"], generated_at=generated, summary=summary)
    renderer.write_day_report_readme(**common)
    renderer.sync_home_readme_from_day_report(**common, paper_evidence_by_id=evidence)
    if deep or quick:
        renderer.update_sidebar(str(docs / "_sidebar.md"), day, deep, quick, evidence,
                                date_label=renderer.format_date_str(day), replace_existing=True)
    renderer.upsert_frontier_sidebar(str(docs))
    renderer.write_day_meta_index_json(str(docs), day, None, [], [],
                                      merged_deep_entries=deep, merged_quick_entries=quick)
    index = json.loads((state_file.parent / "papers.meta.json").read_text())
    if index.get("errors") or index["count"] != len(deep) + len(quick):
        raise RuntimeError("网页元数据索引与累计日报不一致，暂停发布。")
    by_route = {record["entry"]["route"]: record for record in records}
    for item in index["papers"]:
        record = by_route.get(item["paper_id"])
        if record:
            p = record["paper"]
            item.update({"work_type": p.get("work_type", "paper"),
                         "evidence_level": record["provenance"]["evidence_level"],
                         "source_url": p["url"], "discovery_urls": p.get("discovery_urls", [p["url"]]),
                         "recommendation": p.get("recommendation", "legacy_selected"),
                         "intake_tier": p.get("intake_tier", "regular_intake"),
                         "priority_rank": p.get("priority_rank"),
                         "score_components": p.get("score_components", {}),
                         "transferable_mechanism": p.get("transferable_mechanism", ""),
                         "experiment_idea": p.get("experiment_idea", "")})
    atomic_json(state_file.parent / "papers.meta.json", index)
    return [str(state_file.relative_to(root)), str((state_file.parent / "README.md").relative_to(root)),
            str((state_file.parent / "papers.meta.json").relative_to(root)), "docs/README.md", "docs/_sidebar.md"]


def git(root: Path, *args: str) -> str:
    result = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, timeout=180)
    if result.returncode:
        raise RuntimeError(f"Git {' '.join(args[:2])} 失败：{result.stderr.strip()}")
    return result.stdout.rstrip("\n")


def git_preflight(root: Path, branch: str, remote_url: str) -> None:
    if git(root, "remote", "get-url", "origin") != remote_url:
        raise RuntimeError("origin 与指定的论文仓库不一致，拒绝发布。")
    if git(root, "branch", "--show-current") != branch:
        raise RuntimeError(f"每日产物只允许写入配置的运行分支 {branch}。")
    git(root, "fetch", "origin", branch)
    dirty = git(root, "status", "--porcelain", "--untracked-files=all")
    if dirty:
        manifest = read_json(root / ".local-runs/codex-daily/checkpoint-files.json", {})
        hashes = manifest.get("sha256", {})
        if manifest.get("head") != git(root, "rev-parse", "HEAD"):
            raise RuntimeError("工作区含未提交改动且无有效断点，请先处理个人修改。")
        for line in dirty.splitlines():
            relative = line[3:]
            path = root / relative
            if (relative not in hashes or not path.is_file()
                    or hashlib.sha256(path.read_bytes()).hexdigest() != hashes[relative]):
                raise RuntimeError(f"工作区含断点外改动：{relative}，不会自动提交个人修改。")
        remote_head = git(root, "rev-parse", f"origin/{branch}")
        if git(root, "merge-base", "HEAD", f"origin/{branch}") != remote_head:
            raise RuntimeError("上次运行尚未发布且远程已有新提交，需先处理同步，未覆盖任何文件。")
    else:
        git(root, "merge", "--ff-only", f"origin/{branch}")
    # Retry a previous locally committed but unpushed run before new work.
    git(root, "push", "origin", f"HEAD:refs/heads/{branch}")


def save_manifest(root: Path, paths: list[str]) -> None:
    if not (root / ".git").exists():
        return
    previous = read_json(root / ".local-runs/codex-daily/checkpoint-files.json", {})
    previous_paths = list(previous.get("sha256", {})) if previous.get("head") == git(root, "rev-parse", "HEAD") else []
    hashes = {p: hashlib.sha256((root / p).read_bytes()).hexdigest()
              for p in set(paths + previous_paths) if (root / p).is_file()}
    atomic_json(root / ".local-runs/codex-daily/checkpoint-files.json",
                {"head": git(root, "rev-parse", "HEAD"), "sha256": hashes})


def publish(root: Path, paths: list[str], branch: str, day: str) -> str:
    allowed = sorted(set(paths))
    actual = git(root, "status", "--porcelain", "--untracked-files=all")
    for line in actual.splitlines():
        path = line[3:]
        if path not in allowed:
            raise RuntimeError(f"检测到任务生成列表外的变更：{path}；未提交或推送。")
    if allowed:
        git(root, "add", "--", *allowed)
    staged = git(root, "diff", "--cached", "--name-only")
    if staged:
        if not set(staged.splitlines()) <= set(allowed):
            raise RuntimeError("暂存区包含任务外文件，未提交。")
        git(root, "commit", "-m", f"[papers] {day} Codex daily reading\n\n{TRAILERS}")
    git(root, "push", "origin", f"HEAD:refs/heads/{branch}")
    head = git(root, "rev-parse", "HEAD")
    remote = git(root, "ls-remote", "origin", f"refs/heads/{branch}").split()[0]
    if head != remote:
        raise RuntimeError("推送后远程 SHA 核验失败。")
    return head


@contextmanager
def run_lock(root: Path):
    path = root / ".local-runs/codex-daily/run.lock"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w") as handle:
        try:
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as exc:
            raise RuntimeError("另一轮 Codex 日报正在运行，本轮退出。") from exc
        yield


def axis_rotation_plan(profile: dict, state: dict, day: str) -> dict:
    axes = [axis["tag"] for axis in profile["axes"]]
    config = profile.get("axis_rotation", {})
    force_after = max(1, int(config.get("force_after_days", 2)))
    target = max(1, int(config.get("daily_primary_axis_target", 4)))
    rotation = state.setdefault("axis_query_rotation", {})
    counters = rotation.setdefault("days_without_primary_query", {})
    for axis in axes:
        counters.setdefault(axis, 0)
    last_day = rotation.get("last_accounted_day")
    if last_day != day:
        try:
            elapsed = max(1, (datetime.strptime(day, "%Y%m%d") - datetime.strptime(last_day, "%Y%m%d")).days) if last_day else 0
        except ValueError:
            elapsed = 1
        if elapsed:
            for axis in axes:
                counters[axis] = int(counters.get(axis, 0)) + elapsed
        rotation["last_accounted_day"] = day
    forced = [axis for axis in axes if int(counters.get(axis, 0)) >= force_after]
    ranked = sorted(axes, key=lambda axis: (-int(counters.get(axis, 0)), axes.index(axis)))
    selected = list(dict.fromkeys(forced + [axis for axis in ranked if axis not in forced][:max(0, target-len(forced))]))
    return {"primary_axes": selected, "forced_axes": forced,
            "days_without_primary_query": dict(counters), "daily_target": max(target, len(forced))}


def update_axis_rotation(profile: dict, state: dict, day: str, searched_axes: list[str]) -> None:
    rotation = state.setdefault("axis_query_rotation", {})
    counters = rotation.setdefault("days_without_primary_query", {})
    for axis in (row["tag"] for row in profile["axes"]):
        counters.setdefault(axis, 0)
    for axis in set(searched_axes):
        if axis in counters:
            counters[axis] = 0
    rotation["last_accounted_day"] = day
    rotation["last_primary_axes"] = sorted(set(searched_axes))


def lifecycle_upgrade_reason(candidate: dict, existing: dict | None) -> str:
    if not existing:
        return ""
    old_paper = existing.get("paper", {})
    old_analysis = existing.get("analysis", {})
    old_id = str(old_paper.get("id") or existing.get("paper_id") or "")
    new_id = str(candidate.get("id") or "")
    old_version = re.search(r"v(\d+)$", old_id)
    new_version = re.search(r"v(\d+)$", new_id)
    if old_version and new_version and re.sub(r"v\d+$", "", old_id) == re.sub(r"v\d+$", "", new_id) and int(new_version[1]) > int(old_version[1]):
        return f"arXiv 新版本 {new_id}"
    old_level = existing.get("provenance", {}).get("evidence_level", "")
    if old_level in {"abstract_only", "source_summary", "partial_article", "partial_full_text", "technical_article"} and candidate.get("pdf_url"):
        return "由摘要/技术文章升级为论文全文候选"
    old_code = str(old_analysis.get("code_url") or old_paper.get("code_url") or "")
    from codex_research import url_identity
    old_code_key = url_identity(old_code) if old_code else ""
    old_artifact_keys = {url_identity(url) for url in (old_paper.get("artifact_urls") or [])}
    new_artifact_keys = {url_identity(url) for url in (candidate.get("artifact_urls") or [])}
    if new_artifact_keys - old_artifact_keys and not old_code:
        return "发现此前未记录的官方代码/模型仓库"
    if old_code_key and old_code_key not in new_artifact_keys and new_artifact_keys - old_artifact_keys:
        return "发现新的官方项目/代码链接候选"
    return ""


def _frontmatter_value(value):
    if not isinstance(value, str):
        return value
    try:
        return json.loads(value)
    except (json.JSONDecodeError, TypeError):
        return value


def document_history(root: Path, state: dict) -> list[dict]:
    """Index existing cards too, including older cards absent from the run state."""
    rows = [row for records in state.get("records", {}).values() for row in records]
    represented = {str(Path(path)) for row in rows for path in row.get("paths", [])}
    for path in (root / "docs").glob("**/*.md"):
        relative = path.relative_to(root).as_posix()
        if not re.match(r"docs/\d{6}/\d{2}/[^/]+\.md$", relative):
            continue
        if relative in represented or path.name in {"README.md", "_sidebar.md", "discovery.md"}:
            continue
        try:
            content = path.read_text(encoding="utf-8")
            if not content.startswith("---\n"):
                continue
            _, front, body = content.split("---", 2)
            meta = yaml.safe_load(front) or {}
        except (OSError, ValueError, yaml.YAMLError):
            continue
        if not isinstance(meta, dict) or not meta.get("title"):
            continue
        paper_id = str(_frontmatter_value(meta.get("paper_id", "")) or "")
        source_url = str(_frontmatter_value(meta.get("source_url", "")) or meta.get("pdf", "") or "")
        pdf_url = str(meta.get("pdf", "") or "")
        if not paper_id:
            match = re.search(r"\d{4}\.\d{4,5}(?:v\d+)?", source_url + " " + pdf_url + " " + path.name)
            web_id = re.match(r"(web-[a-f0-9]{16})-", path.name)
            paper_id = match.group(0) if match else (web_id.group(1) if web_id else path.stem.split("-", 1)[0])
        if not paper_id:
            continue
        urls = []
        for key in ("discovery_urls_json", "artifact_urls_json"):
            value = _frontmatter_value(meta.get(key, [])) or []
            urls.extend([value] if isinstance(value, str) else value if isinstance(value, list) else [])
        urls.extend(re.findall(r"https?://(?:www\.)?github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", body))
        code_url = str(_frontmatter_value(meta.get("code_url", "")) or "")
        if code_url:
            urls.append(code_url)
        date_match = re.match(r"docs/(\d{6})/(\d{2})/", relative)
        record_date = date_match.group(1) + date_match.group(2) if date_match else ""
        if not record_date:
            continue
        evidence_level = str(_frontmatter_value(meta.get("evidence_level", "unknown")) or "unknown")
        if evidence_level == "unknown":
            if "仅获得论文摘要" in body:
                evidence_level = "abstract_only"
            elif "论文部分全文" in body:
                evidence_level = "partial_full_text"
        route = Path(relative).relative_to("docs").with_suffix("").as_posix()
        raw_tags = _frontmatter_value(meta.get("tags", [])) or []
        if isinstance(raw_tags, str):
            raw_tags = [raw_tags]
        llm_tags = [str(tag) for tag in raw_tags if str(tag).startswith("query:")]
        rows.append({"paper": {"id": paper_id, "title": str(meta["title"]), "url": source_url,
                               "pdf_url": pdf_url, "discovery_urls": list(dict.fromkeys(urls)),
                               "artifact_urls": [url for url in urls if "github.com/" in url or "huggingface.co/" in url],
                               "llm_tags": llm_tags, "research_role": "core"},
                     "entry": {"paper_id": paper_id, "route": route, "title": str(meta["title"]),
                               "section": "deep" if evidence_level == "full_text" else "quick",
                               "tags": [{"kind": "paper", "label": str(tag).removeprefix("paper:")}
                                        for tag in raw_tags if str(tag).startswith("paper:")],
                               "score": meta.get("score"), "evidence": str(meta.get("evidence", ""))},
                     "analysis": {"code_url": code_url, "code_status": str(meta.get("code_status", "")),
                                 "tldr": str(meta.get("tldr", "")), "method": str(meta.get("method", "")),
                                 "result": str(meta.get("result", ""))},
                     "provenance": {"evidence_level": evidence_level}, "paths": [relative],
                     "record_date": record_date, "_document_history": True})
    return rows


def supplement_discovery(root, local, now, profile, audit):
    """Bring the same independent retrieval pass into the web-led agent pipeline."""
    from daily_fetch import run_fetch
    from daily_triage import rank_candidates

    day = now.astimezone(ZONE).strftime("%Y%m%d")
    folder = local / day
    manifest = run_fetch(day_str=day, out_dir=folder, state_path=root / STATE_PATH, docs_dir=root / "docs")
    if manifest["coverage_gaps"]:
        # Never advance last_research_at as if a truncated scan had succeeded.
        raise RuntimeError(f"检索不完整，见 {folder / 'fetch_manifest.json'}：{manifest['coverage_gaps']}")
    papers = json.loads((folder / "arxiv_unseen.json").read_text(encoding="utf-8"))
    report = rank_candidates(papers, profile, now=now)
    report["candidates_sha256"] = manifest["candidates_sha256"]
    atomic_json(folder / "shortlist.json", report)
    by_id = {p["id"]: p for p in papers}
    existing = {pid for row in audit["candidates"] for field in ("source_url", "pdf_url")
                for pid in re.findall(r"arxiv[.]org/(?:abs|pdf)/(\d{4}\.\d{4,5})", row.get(field, ""))}
    # Independent quotas for leading papers, rescues and unusual titles.
    groups = [(report["review_order"], 36), (report["additional_review_ids"], 18),
              ([r["id"] for r in report["unmatched_leads"]], 6)]
    added = []
    for ids, limit in groups:
        chosen = [pid for pid in ids if pid not in existing][:limit]
        for pid in chosen:
            paper = by_id[pid]
            audit["candidates"].append({
                "title": paper["title"], "source_url": paper["url"], "pdf_url": paper["pdf_url"],
                "abstract": paper["abstract"], "authors": paper["authors"], "published": paper["published"],
                "updated": paper["updated"], "work_type": "paper", "discovery_urls": [paper["url"]],
                "connection": "候选信号 " + ", ".join(paper["fetch_channels"]),
                "verification_basis": "arXiv Atom metadata",
            })
            existing.add(pid)
            added.append(pid)
    audit["supplement"] = {"pool": len(papers), "shortlist": report["shortlist_size"], "added": added,
                           "revision_leads": manifest["revision_leads"],
                           "source_warnings": manifest["source_warnings"]}


def research_candidates(root, client, state, now, seen, local, discovery_file=None):
    from codex_research import (load_profile, discover, normalize_candidate, verify_primary,
                                PrimarySource, title_key)
    profile = load_profile(root)
    digest = hashlib.sha256(json.dumps(profile, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    checkpoint = state.get("last_research_at") if state.get("profile_digest") == digest else None
    start = datetime.fromisoformat(checkpoint) - timedelta(days=1) if checkpoint else now - timedelta(days=14)
    known_rows = [dict(r, record_date=date) for date, records in state["records"].items() for r in records]
    known = []
    for row in known_rows[-160:]:
        paper = row.get("paper", {})
        analysis = row.get("analysis", {})
        known.append({"id": paper.get("id", row.get("paper_id")), "title": paper.get("title", row.get("title")),
                      "source_url": paper.get("url", ""),
                      "project_urls": list(dict.fromkeys((paper.get("discovery_urls") or []) + (paper.get("artifact_urls") or []))),
                      "code_url": analysis.get("code_url") or paper.get("code_url", ""),
                      "evidence_level": row.get("provenance", {}).get("evidence_level", "unknown"),
                      "record_date": row.get("record_date")})
    day = now.astimezone(ZONE).strftime("%Y%m%d")
    axis_plan = axis_rotation_plan(profile, state, day)
    if discovery_file:
        audit = read_json(Path(discovery_file), {})
        if not audit.get("actual_search_trace"):
            raise ValueError("导入的检索结果没有实际搜索记录。")
    else:
        search_profile = dict(profile, previous_blind_spot_audit=state.get("next_research_questions", {}),
                              axis_query_plan=axis_plan)
        audit = discover(client, search_profile, start, now, known)
        if profile.get("selection_policy", {}).get("triage", {}).get("supplement_agent"):
            supplement_discovery(root, local, now, profile, audit)
    audit["axis_query_plan"] = axis_plan
    audit["primary_axes_searched"] = sorted(set(audit.get("primary_axes_searched", [])))
    update_axis_rotation(profile, state, day, audit["primary_axes_searched"])
    atomic_json(local / "latest-discovery.json", audit)
    audit["leads"] = []
    audit["verification_failures"] = []
    candidates = []
    for raw in audit["candidates"]:
        try:
            candidates.append(normalize_candidate(raw))
        except ValueError as exc:
            audit["leads"].append(dict(raw, reason=str(exc)))
    day_token = now.astimezone(ZONE).strftime("%Y%m%d")
    retry_queue = state.get("discovery_retry", [])
    ready_retries, deferred_retries = [], []
    for candidate in retry_queue:
        (ready_retries if not candidate.get("retry_after") or candidate["retry_after"] <= day_token else deferred_retries).append(candidate)
    candidates = deduplicate(candidates + state["pending"] + ready_retries, set())
    known_titles = {title_key(p["title"]) for p in known}
    source = PrimarySource()
    verified = []
    retry = list(deferred_retries)
    historical = document_history(root, state)
    for candidate in candidates:
        from codex_research import find_historical_match
        existing = find_historical_match(candidate, historical)
        if existing:
            reason = lifecycle_upgrade_reason(candidate, existing)
            if not reason:
                continue
            existing_date = existing.get("record_date") or next(
                (date for date, rows in state.get("records", {}).items() if existing in rows), "")
            if existing.get("_document_history") and existing_date:
                state.setdefault("records", {}).setdefault(existing_date, []).append(existing)
            candidate = dict(candidate, _lifecycle_update=True,
                             _existing_record_date=existing_date,
                             _existing_record_id=existing.get("paper", {}).get("id", ""),
                             _lifecycle_update_reason=reason)
        elif candidate["id"] in seen or (candidate["id"].startswith("web-") and title_key(candidate["title"]) in known_titles):
            continue
        try:
            paper = candidate if candidate.get("primary_verified") else verify_primary(candidate, source)
            verified.append(paper)
        except (requests.RequestException, ValueError, OSError) as exc:
            audit["verification_failures"].append({"title": candidate["title"], "source_url": candidate["url"], "reason": str(exc)})
            attempt = int(candidate.get("verification_attempts", 0)) + 1
            retry_candidate = {k: v for k, v in candidate.items() if not k.startswith("_")}
            retry_candidate.update({"verification_attempts": attempt,
                                    "retry_after": (now.astimezone(ZONE).date() + timedelta(days=min(7, 2 ** min(attempt, 3)))).strftime("%Y%m%d")})
            retry.append(retry_candidate)
    state["discovery_retry"] = retry
    verified = deduplicate(verified, set())
    print(f"[RESEARCH] {len(audit['candidates'])} discovered, {len(verified)} primary-verified; "
          f"{len(audit['leads'])} leads, {len(retry)} inaccessible/unverified", flush=True)
    return profile, digest, verified, audit


LAST_GATE_REPORT: dict = {"rejected": [], "warnings": [], "watchlist": []}


def watchlist_candidates(papers: list[dict], rejected: list[dict], policy: dict) -> list[dict]:
    """Keep strong near-misses discoverable outside the daily reading queue."""
    if not {"watchlist_min_fit", "watchlist_min_quality"} <= policy.keys():
        return []
    reasons = {row["id"]: row["reason"] for row in rejected}
    items = []
    for paper in papers:
        reason = reasons.get(paper["id"], "")
        if not reason.startswith(("daily_intake_cap(", "below_intake_min_field_fit(")):
            continue
        # Both reasons occur only after total and quality checks have passed.
        scores = paper.get("score_components")
        if not scores or float(scores["field_fit"]) < float(policy["watchlist_min_fit"]):
            continue
        if float(scores["research_quality"]) < float(policy["watchlist_min_quality"]):
            continue
        tags = {tag.removeprefix("query:") for tag in paper.get("llm_tags", [])}
        track = "Autonomous Driving" if "driving" in tags else (
            "Embodied Robotics" if "robotics" in tags else "General / Foundation")
        items.append({"id": paper["id"], "title": paper["title"], "tag": track,
                      "url": paper.get("url") or paper.get("pdf_url"),
                      "summary": paper.get("sidebar_summary") or paper.get("canonical_evidence", "")})
    return items


def update_watchlist(root: Path, day: str, items: list[dict]) -> list[str]:
    from candidates_watchlist import (WATCHLIST_JSON_REL, collect_admitted_ids, load_watchlist,
                                      merge_watchlist, save_watchlist)
    existing = load_watchlist(root / WATCHLIST_JSON_REL)
    merged = merge_watchlist(existing, {day: items}, admitted_ids=collect_admitted_ids(root / "docs"))
    if merged["days"] == existing.get("days", []):
        return []
    return [str(path.relative_to(root)) for path in save_watchlist(root, merged)]


def assign_daily_tiers(papers: list[dict], profile: dict) -> list[dict]:
    """统一入库闸门 + 优先精读分层。被拒记录写入 LAST_GATE_REPORT 供发布脚本落盘审计。"""
    from daily_scoring import gate_daily_papers, score_distribution_warnings

    policy = profile.get("selection_policy", {})
    max_priority = max(0, int(policy.get("priority_reading_daily_max", 4)))
    total_floor = float(policy.get("priority_reading_min_score", 7.5))
    quality_floor = float(policy.get("priority_reading_min_quality", 7.0))
    inspiration_floor = float(policy.get("priority_reading_min_inspiration", 7.0))
    warnings = score_distribution_warnings(papers, profile)
    eligible, rejected = gate_daily_papers(papers, profile)
    LAST_GATE_REPORT["rejected"] = rejected
    LAST_GATE_REPORT["watchlist"] = watchlist_candidates(papers, rejected, policy)
    LAST_GATE_REPORT["warnings"] = warnings
    for message in warnings:
        print(f"[GATE] {message}", flush=True)
    if rejected:
        print(f"[GATE] 入选 {len(eligible)} 篇，拒绝 {len(rejected)} 篇", flush=True)
    priority = [paper for paper in eligible
                if float(paper.get("llm_score", 0)) >= total_floor
                and float(paper.get("score_components", {}).get("research_quality", 0)) >= quality_floor
                and float(paper.get("score_components", {}).get("method_inspiration", 0)) >= inspiration_floor][:max_priority]
    priority_ids = {paper["id"] for paper in priority}
    for rank, paper in enumerate(priority, 1):
        paper["intake_tier"] = "priority_reading"
        paper["priority_rank"] = rank
    for paper in eligible:
        if paper["id"] not in priority_ids:
            paper["intake_tier"] = "regular_intake"
            paper.pop("priority_rank", None)
    return eligible


def run(args) -> dict:
    root = args.root.resolve()
    now = datetime.now(timezone.utc)
    day = now.astimezone(ZONE).strftime("%Y%m%d")
    config = yaml.safe_load((root / "config.yaml").read_text())
    mode = getattr(args, "discovery_mode", "arxiv")
    interests = profiles(config) if mode == "arxiv" else []
    local = root / ".local-runs/codex-daily"
    model = getattr(args, "model", None) or "gpt-6-luna"
    reasoning_effort = getattr(args, "reasoning_effort", None) or "high"
    client = CodexClient(local / "cache", model=model,
                         reasoning_effort=reasoning_effort, timeout=args.timeout)
    print(f"[CODEX] configured model={model}, reasoning_effort={reasoning_effort}", flush=True)
    client.check_login()
    if args.publish:
        git_preflight(root, args.branch, args.remote_url)
    state = read_json(root / STATE_PATH, {"seen": [], "pending": [], "records": {}, "last_retrieved_at": None})
    seen = set(state["seen"]) | document_seen(root)
    checkpoint = state.get("last_retrieved_at")
    start = datetime.fromisoformat(checkpoint) - timedelta(days=1) if checkpoint else now - timedelta(days=args.lookback_days)
    source = ArxivSource()
    candidates = []
    audit = None
    profile = None
    if mode == "agent":
        profile, profile_digest, candidates, audit = research_candidates(
            root, client, state, now, seen, local, getattr(args, "discovery_file", None))
    else:
        for interest in interests:
            batch = source.search(interest["query"], start, now)
            print(f"[FETCH] {interest['tag']}: {len(batch)} papers", flush=True)
            for paper in batch:
                paper["matched_tags"] = [interest["tag"]]
            candidates.extend(batch)
        candidates = deduplicate(candidates + state["pending"], seen)
        profile_digest = hashlib.sha256(json.dumps(interests, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    # A verified follow-up may update a previously read work in place.
    # Other already read versions should never consume a second slot.
    updates = {base_id(p["id"]) for p in candidates if p.get("_lifecycle_update")}
    candidates = deduplicate(candidates, {pid for pid in seen if base_id(pid) not in updates})
    raw_path = local / f"{day}-candidates.json"
    atomic_json(raw_path, {"start": start.isoformat(), "end": now.isoformat(), "papers": candidates})
    prior_ranked = {p["id"]: p for p in state["pending"]} if state.get("profile_digest") == profile_digest else {}
    reusable = []
    unranked = []
    for candidate in candidates:
        previous = prior_ranked.get(candidate["id"])
        if previous and not candidate.get("_lifecycle_update") and all(previous.get(key) == candidate.get(key) for key in ("title", "abstract")):
            reusable.append(previous)
        else:
            unranked.append(candidate)
    if mode == "agent":
        from codex_research import select_research
        ranked = sorted(reusable + select_research(client, unranked, profile),
                        key=lambda p: (p.get("recommendation") == "strong", p["llm_score"], p["updated"]), reverse=True)
        pending = assign_daily_tiers(ranked, profile)
        if audit is not None:
            audit["gate"] = dict(LAST_GATE_REPORT)
    else:
        ranked = sorted(reusable + rank_papers(client, unranked, interests), key=lambda p: (p["llm_score"], p["updated"], p["id"]), reverse=True)
        pending = [p for p in ranked if p["llm_score"] >= args.min_score]
    state["profile_digest"] = profile_digest
    state["pending"] = [{k: v for k, v in p.items() if not k.startswith("_")} for p in pending]
    # The fetch cursor advances only once every retrieved candidate was successfully assessed.
    state["last_retrieved_at"] = now.isoformat()
    if mode == "agent":
        state["last_research_at"] = now.isoformat()
    atomic_json(root / STATE_PATH, state)
    save_manifest(root, [str(STATE_PATH)])
    renderer = load_renderer(root)
    records = state["records"].setdefault(day, [])
    slots = len(pending) if args.max_papers is None else max(0, args.max_papers - len(records))
    failures = []
    lifecycle_updated_paths = []
    lifecycle_update_events = []
    stopped_reason = ""
    for paper in pending[:slots]:
        print(f"[READ] {paper['id']} {paper['title']}", flush=True)
        if paper.get("pdf_url"):
            if mode == "agent" and not paper["pdf_url"].startswith("https://arxiv.org/"):
                from codex_research import PrimarySource
                evidence = full_text(PrimarySource(), paper, local / "pdf")
            else:
                evidence = full_text(source, paper, local / "pdf")
        else:
            from codex_research import article_evidence, PrimarySource
            evidence = article_evidence(paper, PrimarySource())
        if mode == "agent" and evidence["level"] in ("abstract_only", "source_summary"):
            # Keep useful but inaccessible work pending; do not turn an empty shell into a reading note.
            failures.append({"paper_id": paper["id"], "error": evidence["error"]})
            if audit is not None:
                audit["leads"].append({"title": paper["title"], "source_url": paper["url"],
                                      "reason": "尚未取得可核验正文，保留待续，不作为精读入库。"})
            continue
        try:
            analysis = analyze(client, paper, evidence)
        except CodexError as exc:
            # No daily count cap: resource limits must leave an honest checkpoint and
            # still publish completed work, instead of discarding the entire day's output.
            stopped_reason = str(exc)
            break
        existing_record = None
        if paper.get("_lifecycle_update"):
            existing_date = paper.get("_existing_record_date", "")
            existing_record = next((row for row in state.get("records", {}).get(existing_date, [])
                                    if row.get("paper", {}).get("id") == paper.get("_existing_record_id")), None)
            if not existing_record:
                raise RuntimeError(f"历史论文卡片状态已变化，拒绝重复写入：{paper['title']}")
        record = write_paper(renderer, root, day, paper, analysis, evidence, existing_record=existing_record)
        if existing_record:
            prior_date_records = state["records"][paper["_existing_record_date"]]
            index = prior_date_records.index(existing_record)
            prior_date_records[index] = record
            lifecycle_updated_paths.extend(record["paths"])
            lifecycle_update_events.append({"paper_id": paper["id"], "title": paper["title"],
                                            "date": paper["_existing_record_date"],
                                            "reason": paper.get("_lifecycle_update_reason", ""),
                                            "path": record["paths"][0]})
        else:
            records.append(record)
        state["seen"] = sorted(set(state["seen"]) | {paper["id"]})
        state["pending"] = [p for p in state["pending"] if base_id(p["id"]) != base_id(paper["id"])]
        atomic_json(root / STATE_PATH, state)
        save_manifest(root, [str(STATE_PATH)] + [p for r in records for p in r["paths"]] + lifecycle_updated_paths)
        if evidence["error"]:
            failures.append({"paper_id": paper["id"], "error": evidence["error"]})
    prior_manifest = read_json(local / "checkpoint-files.json", {})
    prior_paths = list(prior_manifest.get("sha256", {}))
    paths = [str(STATE_PATH)] + prior_paths
    for record in records:
        paths.extend(record["paths"])
    paths.extend(lifecycle_updated_paths)
    report_path = Path("archive/codex_daily") / f"{day}.json"
    day_dir = Path("docs") / day[:6] / day[6:]
    expected = paths + [str(day_dir / n) for n in ("_daily_state.json", "README.md", "papers.meta.json")]
    expected += ["docs/README.md", "docs/_sidebar.md", str(report_path)]
    if audit:
        expected += [str(day_dir / "discovery.md"), str(day_dir / "_discovery.json")]
    if profile:
        expected += [str(day_dir / "research_digest.md"), "docs/research/README.md", "docs/research/map.json", "archive/codex_daily/research_map.json"]
    fallback = (f"本日已完成 {len(records)} 项研究阅读，仍有 {len(state['pending'])} 项待续。"
                "分析调用中断，已保留完成的论文与断点；本简报为运行统计，不添加研究结论。") if stopped_reason else None
    if not fallback and not records and failures:
        fallback = f"检索已完成，{len(state['pending'])} 项候选待正文核验；未将仅摘要材料作为精读入库。"
    try:
        prior_days = {match[1] + match[2] for p in prior_paths + lifecycle_updated_paths
                      if (match := re.match(r"docs/(\d{6})/(\d{2})/", p)) and match[1] + match[2] != day}
        for previous_day in sorted(prior_days):
            if state["records"].get(previous_day):
                paths += render_daily(renderer, root, previous_day, state["records"][previous_day], client, fallback)
        paths += render_daily(renderer, root, day, records, client, fallback)
        if audit:
            from codex_research import discovery_report
            if "watchlist_min_fit" in profile.get("selection_policy", {}):
                expected += ["docs/candidates/index.json", "docs/candidates/README.md"]
                paths += update_watchlist(root, day, audit["gate"]["watchlist"])
            paths += discovery_report(root, day, audit)
        if profile:
            from codex_research import research_digest
            paths += research_digest(root, day, state, profile, client, bool(stopped_reason))
            atomic_json(root / STATE_PATH, state)
    finally:
        save_manifest(root, expected)
    report = {"date": day, "timezone": "Asia/Shanghai", "source": "multi_source_agent" if mode == "agent" else "arxiv",
              "backend": "codex_subscription", "model": client.model,
              "reasoning_effort": client.reasoning_effort,
              "retrieved_candidates": len(candidates),
              "completed_today": len(records), "pending": len(state["pending"]),
              "priority_reading_today": sum(p.get("intake_tier") == "priority_reading" for p in pending),
              "regular_intake_today": sum(p.get("intake_tier") == "regular_intake" for p in pending),
              "lifecycle_updates": lifecycle_update_events,
              "axis_query_rotation": state.get("axis_query_rotation", {}),
              "full_text": sum(r["provenance"]["evidence_level"] == "full_text" for r in records),
              "technical_articles": sum(r["provenance"]["evidence_level"] == "technical_article" for r in records),
              "daily_limit": args.max_papers, "stopped_reason": stopped_reason,
              "fulltext_deferred": len(failures),
              "abstract_or_partial": sum(r["provenance"]["evidence_level"] in {
                  "partial_full_text", "abstract_only", "partial_article", "source_summary"} for r in records),
              "coverage_incomplete": [row["lane"] for row in (audit or {}).get("coverage", [])
                                       if row["status"] in ("blocked", "unavailable", "not_attempted")],
              "codex_calls": client.calls, "cache_hits": client.cache_hits,
              "generated_at": now.isoformat(), "publication": "pending" if args.publish else "not_requested"}
    atomic_json(root / report_path, report)
    atomic_json(local / f"{day}-fulltext-errors.json", failures)
    paths.append(str(report_path))
    save_manifest(root, paths)
    atomic_json(local / "generated-paths.json", sorted(set(paths)))
    if args.publish:
        report["commit"] = publish(root, paths, args.branch, day)
        report["publication"] = "verified"
    # Keep delivery receipt outside Git to avoid a self-referential commit SHA.
    atomic_json(local / "last-run.json", report)
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--max-papers", type=int, default=None,
                        help="仅用于人工小批量验证的可选上限；每日任务默认无篇数上限。")
    parser.add_argument("--discovery-mode", choices=("agent", "arxiv"), default="agent")
    parser.add_argument("--discovery-file", type=Path, default=None,
                        help="人工复用带实际搜索记录的本轮发现清单；日常默认实时Agent检索。")
    parser.add_argument("--lookback-days", type=int, default=9)
    parser.add_argument("--min-score", type=float, default=7)
    parser.add_argument("--model", default="gpt-6-luna",
                        help="Codex 模型；每日任务默认使用 GPT-6 Luna。")
    parser.add_argument("--reasoning-effort", choices=("low", "medium", "high", "xhigh", "max"),
                        default="high", help="Codex 推理强度；每日任务默认 high。")
    parser.add_argument("--timeout", type=int, default=1800)
    parser.add_argument("--publish", action="store_true")
    parser.add_argument("--branch", default="main")
    parser.add_argument("--remote-url", default=DEFAULT_REPO)
    args = parser.parse_args()
    if (args.max_papers is not None and args.max_papers < 1) or not 0 <= args.min_score <= 10:
        parser.error("可选 max-papers 必须大于0，min-score 必须在0–10之间。")
    try:
        with run_lock(args.root.resolve()):
            print(json.dumps(run(args), ensure_ascii=False, indent=2))
        return 0
    except Exception as exc:
        atomic_json(args.root.resolve() / ".local-runs/codex-daily/last-run.json",
                    {"publication": "failed", "error": str(exc),
                     "generated_at": datetime.now(timezone.utc).isoformat()})
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
