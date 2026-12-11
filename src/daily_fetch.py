"""每日多源候选抓取工具：替代临时手写抓取脚本，从根源消除漏召回。

设计要点（针对 2026-12-11 漏召回 arXiv:2612.11222 的根因修复）：
1. 按时间窗分页而非固定条数截断：对 cs.CV / cs.RO / cs.AI / cs.LG / eess.SY 按 submittedDate
   持续翻页，直到该分类最旧条目早于 `now - lookback_days`（默认 7 天），杜绝热门分类被 120 篇截断。
2. 三通道互补召回：
   - 通道 A：核心分类时间窗全量分页扫库（不漏任何近期 cs.CV/RO/AI/LG/eess.SY 论文）；
   - 通道 B：跨全部分类的核心主题词定向 arXiv API 查询（默认 14 天，覆盖小众/跨学科分类）；
   - 通道 C：近 5 天 Hugging Face Daily Papers + 可选外部 ID/Awesome 清单反查补齐 arXiv 元数据。
3. 可靠网络传输与重试：优先使用 curl（或带重试的 requests），遇到 IncompleteRead / 超时自动退避重试；
   绝不静默跳过失败分类，输出完整 fetch_manifest.json 并做覆盖完整性校验（核心分类未达到截止时间窗或
   全页失败时默认返回非零退出码，除非显式传 --allow-partial）。
4. 自动全量去重：合并 archive/codex_daily/state.json 与 docs/ 已有笔记（统一去版本号比对）。

用法：
    .venv-codex/bin/python src/daily_fetch.py --day 20261211 --out-dir .local-runs/gemini-daily/run_20261211
"""
from __future__ import annotations

import argparse
import email.utils
import json
import re
import subprocess
import sys
import time
import urllib.parse
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Callable

ROOT = Path(__file__).resolve().parents[1]
STATE_PATH = ROOT / "archive" / "codex_daily" / "state.json"
DOCS_DIR = ROOT / "docs"

NS = {
    "atom": "http://www.w3.org/2005/Atom",
    "arxiv": "http://arxiv.org/schemas/atom",
}

DEFAULT_CATEGORIES = ("cs.RO", "cs.CV", "cs.AI", "cs.LG", "cs.CL", "eess.SY")

# 跨全部分类的定向高优先级查询（全覆盖 9 条研究轴，兜底落在 cs.GR / eess.IV / stat.ML 等非核心分类的重磅论文）
DEFAULT_TARGETED_QUERIES: dict[str, str] = {
    "driving_core": (
        'all:("autonomous driving" OR "driving world" OR "driving worlds" '
        'OR "driving simulator" OR "end-to-end driving" OR "driving policy" OR "driving VLA")'
    ),
    "wam_vla_core": (
        'all:("world action model" OR "world-action model" OR "vision-language-action" '
        'OR "video world model" OR "interactive world model" OR "world simulator")'
    ),
    "embodied_core": (
        'all:("humanoid locomotion" OR "dexterous manipulation" OR "bimanual manipulation" '
        'OR "embodied agent" OR "sim-to-real" OR "visuomotor policy")'
    ),
    "geometry_3d_core": (
        'all:("4D Gaussian" OR "feed-forward 3D" OR "3D reconstruction" '
        'OR "spatial intelligence" OR "point tracking" OR "visual odometry")'
    ),
    "flow_realtime_core": (
        'all:("flow matching" OR "rectified flow" OR "meanflow" '
        'OR "consistency model" OR "diffusion policy" OR "speculative decoding")'
    ),
    "memory_ttt_agent_core": (
        'all:("test-time training" OR "test-time adaptation" OR "fast weights" '
        'OR "linear attention" OR "looped transformer" OR "long-horizon memory")'
    ),
    "rlvr_eval_core": (
        'all:("RLVR" OR "GRPO" OR "reward hacking" OR "closed-loop evaluation" '
        'OR "reinforcement fine-tuning" OR "sim-to-real gap")'
    ),
}

# 核心更新通道（按 lastUpdatedDate 补扫近 3 天大修/发代码/录用更新的 v2/v3 重磅工作）
DEFAULT_UPDATED_QUERIES: dict[str, str] = {
    "driving_updated": DEFAULT_TARGETED_QUERIES["driving_core"],
    "wam_vla_updated": DEFAULT_TARGETED_QUERIES["wam_vla_core"],
}

# 活跃的社区 Awesome 论文追踪仓库（间接覆盖 X/学术社区每日新搬运的论文，仅提取近两月前缀避免拉入陈旧条目）
DEFAULT_AWESOME_FEEDS: dict[str, str] = {
    "awesome_world_model": "https://raw.githubusercontent.com/LMD0311/Awesome-World-Model/main/README.md",
    "awesome_embodied_vla": "https://raw.githubusercontent.com/jonyzhang2023/awesome-embodied-vla-va-vln/main/README.md",
}

# 顶级 AI 实验室官方 RSS / Atom 订阅源（零登录、零反爬，第一时间覆盖同步在 X 发布的重磅博客与技术报告）
DEFAULT_LAB_RSS_FEEDS: dict[str, str] = {
    "deepmind": "https://deepmind.google/blog/rss.xml",
    "google_research": "https://research.google/blog/rss/",
    "openai": "https://openai.com/news/rss.xml",
    "huggingface_blog": "https://huggingface.co/blog/feed.xml",
    "bair": "https://bair.berkeley.edu/blog/feed.xml",
    "nvidia_developer": "https://developer.nvidia.com/blog/feed/",
}


def strip_version(paper_id: str) -> str:
    return re.sub(r"v\d+$", "", str(paper_id or "").strip())


def parse_iso_utc(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        dt = datetime.fromisoformat(str(value).strip().replace("Z", "+00:00"))
    except ValueError:
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def load_seen_ids(state_path: Path = STATE_PATH, docs_dir: Path = DOCS_DIR) -> set[str]:
    seen: set[str] = set()
    if state_path.exists():
        data = json.loads(state_path.read_text(encoding="utf-8"))
        for item in data.get("seen", []):
            raw = str(item).strip()
            if raw:
                seen.add(raw)
                seen.add(strip_version(raw))
    if docs_dir.exists():
        for md in docs_dir.rglob("*.md"):
            m = re.match(r"^(\d{4}\.\d{4,5})(?:v\d+)?-", md.name)
            if m:
                seen.add(m.group(1))
    return seen


def http_get_text(url: str, *, retries: int = 3, timeout: int = 45, backoff: float = 2.0) -> str:
    """使用 curl 拉取响应并自动指数退避重试，避免 urllib 在大响应上触发 IncompleteRead。"""
    last_err = ""
    for attempt in range(1, retries + 1):
        proc = subprocess.run(
            [
                "curl",
                "-fsSL",
                "--compressed",
                "--http1.1",
                "--max-time",
                str(timeout),
                "-A",
                "daily-paper-reader/2.0 (https://github.com/Mateo-Wang/daily-paper-reader)",
                url,
            ],
            capture_output=True,
        )
        stdout = proc.stdout.decode("utf-8", errors="replace") if proc.stdout else ""
        stderr = proc.stderr.decode("utf-8", errors="replace") if proc.stderr else ""
        if proc.returncode == 0 and stdout.strip():
            return stdout
        last_err = stderr.strip() or f"exit={proc.returncode}"
        if attempt < retries:
            time.sleep(backoff * attempt)
    raise RuntimeError(f"GET failed after {retries} attempts ({url}): {last_err}")


def parse_arxiv_feed(xml_text: str) -> list[dict]:
    root = ET.fromstring(xml_text.encode("utf-8"))
    papers: list[dict] = []
    for entry in root.findall("atom:entry", NS):
        raw_id = (entry.findtext("atom:id", "", NS) or "").strip()
        m = re.search(r"(\d{4}\.\d{4,5}(?:v\d+)?)", raw_id)
        if not m:
            continue
        vid = m.group(1)
        bid = strip_version(vid)
        title = re.sub(r"\s+", " ", (entry.findtext("atom:title", "", NS) or "").strip())
        abstract = re.sub(r"\s+", " ", (entry.findtext("atom:summary", "", NS) or "").strip())
        published = (entry.findtext("atom:published", "", NS) or "").strip()
        updated = (entry.findtext("atom:updated", "", NS) or "").strip()
        authors = [
            re.sub(r"\s+", " ", (a.findtext("atom:name", "", NS) or "").strip())
            for a in entry.findall("atom:author", NS)
            if (a.findtext("atom:name", "", NS) or "").strip()
        ]
        categories = [
            c.attrib.get("term", "").strip()
            for c in entry.findall("atom:category", NS)
            if c.attrib.get("term", "").strip()
        ]
        papers.append(
            {
                "id": bid,
                "versioned_id": vid,
                "title": title,
                "abstract": abstract,
                "published": published,
                "updated": updated,
                "authors": authors,
                "categories": categories,
                "url": f"https://arxiv.org/abs/{bid}",
                "pdf_url": f"https://arxiv.org/pdf/{bid}.pdf",
                "source": "arxiv",
            }
        )
    return papers


def fetch_arxiv_window(
    search_query: str,
    cutoff_utc: datetime,
    *,
    sort_by: str = "submittedDate",
    page_size: int = 200,
    max_items: int = 4000,
    sleep_sec: float = 1.5,
    fetcher: Callable[[str], str] = http_get_text,
) -> tuple[list[dict], dict]:
    """按 submittedDate 或 lastUpdatedDate 倒序持续翻页，直到最旧条目早于 cutoff_utc 或达到 max_items。"""
    collected: list[dict] = []
    pages = 0
    reached_cutoff = False
    earliest_dt: datetime | None = None
    latest_dt: datetime | None = None
    errors: list[str] = []
    date_field = "updated" if sort_by == "lastUpdatedDate" else "published"

    for start in range(0, max_items, page_size):
        url = (
            "https://export.arxiv.org/api/query?"
            + urllib.parse.urlencode(
                {
                    "search_query": search_query,
                    "sortBy": sort_by,
                    "sortOrder": "descending",
                    "start": str(start),
                    "max_results": str(page_size),
                }
            )
        )
        try:
            xml_text = fetcher(url)
            batch = parse_arxiv_feed(xml_text)
        except Exception as exc:
            errors.append(f"start={start}: {exc}")
            break

        pages += 1
        if not batch:
            reached_cutoff = True
            break

        for p in batch:
            stamp_dt = parse_iso_utc(p.get(date_field)) or parse_iso_utc(p.get("published"))
            if stamp_dt is not None:
                if latest_dt is None or stamp_dt > latest_dt:
                    latest_dt = stamp_dt
                if earliest_dt is None or stamp_dt < earliest_dt:
                    earliest_dt = stamp_dt
            if stamp_dt is None or stamp_dt >= cutoff_utc:
                collected.append(p)

        if earliest_dt is not None and earliest_dt < cutoff_utc:
            reached_cutoff = True
            break
        if len(batch) < page_size:
            reached_cutoff = True
            break
        if sleep_sec > 0:
            time.sleep(sleep_sec)

    stats = {
        "query": search_query,
        "sort_by": sort_by,
        "pages": pages,
        "raw_in_window": len(collected),
        "reached_cutoff": reached_cutoff,
        "earliest_seen": earliest_dt.isoformat() if earliest_dt else None,
        "latest_seen": latest_dt.isoformat() if latest_dt else None,
        "errors": errors,
    }
    return collected, stats


def fetch_arxiv_by_ids(
    ids: list[str],
    *,
    batch_size: int = 50,
    sleep_sec: float = 1.0,
    fetcher: Callable[[str], str] = http_get_text,
) -> tuple[list[dict], list[str]]:
    clean_ids = sorted({strip_version(x) for x in ids if re.fullmatch(r"\d{4}\.\d{4,5}", strip_version(x))})
    results: list[dict] = []
    errors: list[str] = []
    for i in range(0, len(clean_ids), batch_size):
        chunk = clean_ids[i : i + batch_size]
        url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
            {"id_list": ",".join(chunk), "max_results": str(len(chunk))}
        )
        try:
            results.extend(parse_arxiv_feed(fetcher(url)))
        except Exception as exc:
            errors.append(f"id_list[{i}:{i+len(chunk)}]: {exc}")
        if sleep_sec > 0 and i + batch_size < len(clean_ids):
            time.sleep(sleep_sec)
    return results, errors


def fetch_hf_daily_window(
    day_dt: datetime,
    *,
    hf_days: int = 5,
    fetcher: Callable[[str], str] = http_get_text,
) -> tuple[list[dict], dict]:
    papers: dict[str, dict] = {}
    dates_ok: list[str] = []
    errors: list[str] = []
    for offset in range(hf_days):
        d_str = (day_dt - timedelta(days=offset)).strftime("%Y-%m-%d")
        url = f"https://huggingface.co/api/daily_papers?date={d_str}"
        try:
            raw = json.loads(fetcher(url))
            if isinstance(raw, list):
                dates_ok.append(d_str)
                for item in raw:
                    p = item.get("paper") or item
                    bid = strip_version(p.get("id") or "")
                    if bid and bid not in papers:
                        papers[bid] = {
                            "id": bid,
                            "title": p.get("title", ""),
                            "upvotes": p.get("upvotes", 0),
                            "date": d_str,
                        }
        except Exception as exc:
            errors.append(f"{d_str}: {exc}")
    # 同步补充 HF Trending（捕获过去一周在 X / 社区持续发酵的热门论文）
    trending_url = "https://huggingface.co/api/daily_papers?sort=trending"
    try:
        raw_t = json.loads(fetcher(trending_url))
        if isinstance(raw_t, list):
            for item in raw_t:
                p = item.get("paper") or item
                bid = strip_version(p.get("id") or "")
                if bid and bid not in papers:
                    papers[bid] = {
                        "id": bid,
                        "title": p.get("title", ""),
                        "upvotes": p.get("upvotes", 0),
                        "date": "trending",
                    }
                elif bid in papers:
                    papers[bid]["upvotes"] = max(int(papers[bid].get("upvotes", 0) or 0), int(p.get("upvotes", 0) or 0))
    except Exception as exc:
        errors.append(f"trending: {exc}")
    return list(papers.values()), {"dates_ok": dates_ok, "count": len(papers), "errors": errors}


def _recent_arxiv_prefixes(day_dt: datetime) -> tuple[str, ...]:
    """返回当日所属月份与上个月的 arXiv YYMM 前缀（避免把 Awesome 仓库里几百篇旧论文一次性灌入）。"""
    cur = day_dt.strftime("%y%m")
    prev_dt = (day_dt.replace(day=1) - timedelta(days=1))
    prev = prev_dt.strftime("%y%m")
    return (cur, prev)


def fetch_awesome_recent_ids(
    day_dt: datetime,
    *,
    feeds: dict[str, str] = DEFAULT_AWESOME_FEEDS,
    fetcher: Callable[[str], str] = http_get_text,
) -> tuple[dict[str, list[str]], dict]:
    prefixes = _recent_arxiv_prefixes(day_dt)
    by_source: dict[str, list[str]] = {}
    errors: list[str] = []
    for name, url in feeds.items():
        try:
            text = fetcher(url)
            found = {
                strip_version(m)
                for m in re.findall(r"\b(\d{4}\.\d{4,5}(?:v\d+)?)\b", text)
                if m[:4] in prefixes
            }
            by_source[name] = sorted(found)
        except Exception as exc:
            errors.append(f"{name}: {exc}")
    total_unique = len({pid for ids in by_source.values() for pid in ids})
    return by_source, {"sources_ok": list(by_source), "recent_prefixes": list(prefixes), "unique_ids": total_unique, "errors": errors}


def _parse_feed_datetime(raw: str | None) -> datetime | None:
    if not raw:
        return None
    dt = parse_iso_utc(raw)
    if dt is not None:
        return dt
    try:
        dt = email.utils.parsedate_to_datetime(raw.strip())
        return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
    except (TypeError, ValueError):
        return None


def parse_rss_or_atom(xml_text: str, source_name: str, cutoff_utc: datetime) -> list[dict]:
    root = ET.fromstring(xml_text.encode("utf-8"))
    items: list[dict] = []
    # RSS 2.0 <item>
    for item in root.findall(".//item"):
        title = re.sub(r"\s+", " ", (item.findtext("title") or "").strip())
        link = (item.findtext("link") or "").strip()
        pub_raw = (item.findtext("pubDate") or item.findtext("{http://purl.org/dc/elements/1.1/}date") or "").strip()
        pub_dt = _parse_feed_datetime(pub_raw)
        if pub_dt is not None and pub_dt < cutoff_utc:
            continue
        desc = re.sub(r"<[^>]+>", " ", (item.findtext("description") or "") + " " + (item.findtext("{http://purl.org/rss/1.0/modules/content/}encoded") or ""))
        desc = re.sub(r"\s+", " ", desc).strip()
        arxiv_ids = sorted({strip_version(m) for m in re.findall(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5}(?:v\d+)?)", link + " " + desc)})
        if title or link:
            items.append({
                "source": source_name,
                "title": title,
                "url": link,
                "published": pub_dt.isoformat() if pub_dt else pub_raw,
                "summary": desc[:400],
                "arxiv_ids": arxiv_ids,
            })
    # Atom <entry>
    if not items:
        for entry in root.findall("atom:entry", NS):
            title = re.sub(r"\s+", " ", (entry.findtext("atom:title", "", NS) or "").strip())
            link_el = entry.find("atom:link[@rel='alternate']", NS) or entry.find("atom:link", NS)
            link = (link_el.attrib.get("href", "") if link_el is not None else "").strip()
            pub_raw = (entry.findtext("atom:published", "", NS) or entry.findtext("atom:updated", "", NS) or "").strip()
            pub_dt = _parse_feed_datetime(pub_raw)
            if pub_dt is not None and pub_dt < cutoff_utc:
                continue
            desc = re.sub(
                r"<[^>]+>",
                " ",
                (entry.findtext("atom:summary", "", NS) or "") + " " + (entry.findtext("atom:content", "", NS) or ""),
            )
            desc = re.sub(r"\s+", " ", desc).strip()
            arxiv_ids = sorted({strip_version(m) for m in re.findall(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5}(?:v\d+)?)", link + " " + desc)})
            if title or link:
                items.append({
                    "source": source_name,
                    "title": title,
                    "url": link,
                    "published": pub_dt.isoformat() if pub_dt else pub_raw,
                    "summary": desc[:400],
                    "arxiv_ids": arxiv_ids,
                })
    return items


def fetch_lab_rss_window(
    cutoff_utc: datetime,
    *,
    feeds: dict[str, str] = DEFAULT_LAB_RSS_FEEDS,
    fetcher: Callable[[str], str] = http_get_text,
) -> tuple[list[dict], dict]:
    posts: list[dict] = []
    sources_ok: list[str] = []
    errors: list[str] = []
    for name, url in feeds.items():
        try:
            xml_text = fetcher(url)
            parsed = parse_rss_or_atom(xml_text, name, cutoff_utc)
            sources_ok.append(name)
            posts.extend(parsed)
        except Exception as exc:
            errors.append(f"{name}: {exc}")
    posts.sort(key=lambda x: x.get("published") or "", reverse=True)
    extracted_ids = sorted({pid for post in posts for pid in post.get("arxiv_ids", [])})
    return posts, {"sources_ok": sources_ok, "post_count": len(posts), "arxiv_ids": extracted_ids, "errors": errors}


def run_fetch(
    *,
    day_str: str,
    out_dir: Path,
    categories: tuple[str, ...] = DEFAULT_CATEGORIES,
    lookback_days: int = 7,
    targeted_lookback_days: int = 14,
    updated_lookback_days: int = 3,
    hf_days: int = 5,
    lab_rss_days: int = 7,
    enable_community_feeds: bool = True,
    page_size: int = 200,
    max_items_per_cat: int = 4000,
    extra_ids_path: Path | None = None,
    x_ids_path: Path | None = None,
    state_path: Path = STATE_PATH,
    docs_dir: Path = DOCS_DIR,
    fetcher: Callable[[str], str] = http_get_text,
    sleep_sec: float = 1.5,
) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    day_dt = datetime.strptime(day_str, "%Y%m%d").replace(hour=23, minute=59, tzinfo=timezone(timedelta(hours=8)))
    day_utc = day_dt.astimezone(timezone.utc)
    cat_cutoff = day_utc - timedelta(days=lookback_days)
    targeted_cutoff = day_utc - timedelta(days=targeted_lookback_days)
    updated_cutoff = day_utc - timedelta(days=updated_lookback_days)
    lab_rss_cutoff = day_utc - timedelta(days=lab_rss_days)

    seen = load_seen_ids(state_path=state_path, docs_dir=docs_dir)
    by_id: dict[str, dict] = {}
    channel_stats: dict[str, dict] = {
        "categories": {},
        "targeted": {},
        "updated": {},
        "hf_daily": {},
        "awesome_feeds": {},
        "lab_rss": {},
        "backfill_ids": {},
    }
    coverage_gaps: list[str] = []

    def merge_paper(p: dict, channel_tag: str) -> None:
        bid = strip_version(p["id"])
        if bid in seen or p.get("versioned_id", "") in seen:
            return
        if bid not in by_id:
            entry = dict(p)
            entry["id"] = bid
            entry["fetch_channels"] = [channel_tag]
            by_id[bid] = entry
        else:
            ch = by_id[bid].setdefault("fetch_channels", [])
            if channel_tag not in ch:
                ch.append(channel_tag)

    # Channel A: Exhaustive category window sweep
    for cat in categories:
        items, st = fetch_arxiv_window(
            f"cat:{cat}",
            cat_cutoff,
            page_size=page_size,
            max_items=max_items_per_cat,
            sleep_sec=sleep_sec,
            fetcher=fetcher,
        )
        channel_stats["categories"][cat] = st
        for p in items:
            merge_paper(p, f"cat:{cat}")
        if st["errors"]:
            coverage_gaps.append(f"category {cat} fetch errors: {st['errors']}")
        if not st["reached_cutoff"]:
            coverage_gaps.append(
                f"category {cat} did not reach cutoff {cat_cutoff.date()} "
                f"(earliest={st['earliest_seen']}, pages={st['pages']})"
            )

    # Channel B: Cross-category targeted domain queries
    for name, q in DEFAULT_TARGETED_QUERIES.items():
        items, st = fetch_arxiv_window(
            q,
            targeted_cutoff,
            page_size=min(page_size, 150),
            max_items=600,
            sleep_sec=sleep_sec,
            fetcher=fetcher,
        )
        channel_stats["targeted"][name] = st
        for p in items:
            merge_paper(p, f"targeted:{name}")
        if st["errors"]:
            coverage_gaps.append(f"targeted query {name} errors: {st['errors']}")

    # Channel B2: Recent major v2/v3 revisions (lastUpdatedDate) for core driving/WAM/VLA topics
    if updated_lookback_days > 0:
        for name, q in DEFAULT_UPDATED_QUERIES.items():
            items, st = fetch_arxiv_window(
                q,
                updated_cutoff,
                sort_by="lastUpdatedDate",
                page_size=min(page_size, 150),
                max_items=300,
                sleep_sec=sleep_sec,
                fetcher=fetcher,
            )
            channel_stats["updated"][name] = st
            for p in items:
                merge_paper(p, f"updated:{name}")
            if st["errors"]:
                coverage_gaps.append(f"updated query {name} errors: {st['errors']}")

    # Channel C: Multi-day HF Daily + Trending
    hf_papers, hf_st = fetch_hf_daily_window(day_dt, hf_days=hf_days, fetcher=fetcher)
    channel_stats["hf_daily"] = hf_st
    if hf_st["errors"] and not hf_st["dates_ok"]:
        coverage_gaps.append(f"hf_daily failed completely: {hf_st['errors']}")

    # Channel D & E: Active Awesome trackers + Top AI Lab official RSS feeds (indirect X / lab-launch coverage)
    awesome_by_source: dict[str, list[str]] = {}
    lab_posts: list[dict] = []
    if enable_community_feeds:
        awesome_by_source, aw_st = fetch_awesome_recent_ids(day_dt, fetcher=fetcher)
        channel_stats["awesome_feeds"] = aw_st
        lab_posts, lab_st = fetch_lab_rss_window(lab_rss_cutoff, fetcher=fetcher)
        channel_stats["lab_rss"] = lab_st

    def _load_id_file(path: Path | None) -> list[str]:
        if not path or not path.exists():
            return []
        raw_extra = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(raw_extra, dict):
            extra_list = [x for vals in raw_extra.values() for x in (vals if isinstance(vals, list) else [vals])]
        else:
            extra_list = list(raw_extra)
        ids_out: list[str] = []
        for x in extra_list:
            bid = strip_version(x.get("id") if isinstance(x, dict) else str(x))
            if bid:
                ids_out.append(bid)
        return ids_out

    x_ids = sorted(set(_load_id_file(x_ids_path)))
    extra_ids = sorted(set(_load_id_file(extra_ids_path)))
    awesome_ids_flat = sorted({pid for ids in awesome_by_source.values() for pid in ids})
    lab_arxiv_ids = sorted({pid for post in lab_posts for pid in post.get("arxiv_ids", [])})
    for bid in x_ids:
        if bid in by_id:
            ch = by_id[bid].setdefault("fetch_channels", [])
            if "x_social" not in ch:
                ch.append("x_social")
    for bid in awesome_ids_flat:
        if bid in by_id:
            ch = by_id[bid].setdefault("fetch_channels", [])
            if "awesome_feed" not in ch:
                ch.append("awesome_feed")
    for bid in lab_arxiv_ids:
        if bid in by_id:
            ch = by_id[bid].setdefault("fetch_channels", [])
            if "lab_rss" not in ch:
                ch.append("lab_rss")

    missing_external_ids: list[str] = [
        p["id"] for p in hf_papers if p["id"] not in seen and p["id"] not in by_id
    ]
    for bid in extra_ids + x_ids + awesome_ids_flat + lab_arxiv_ids:
        if bid not in seen and bid not in by_id:
            missing_external_ids.append(bid)

    x_id_set = set(x_ids)
    awesome_id_set = set(awesome_ids_flat)
    lab_id_set = set(lab_arxiv_ids)
    if missing_external_ids:
        resolved, res_errs = fetch_arxiv_by_ids(missing_external_ids, sleep_sec=sleep_sec, fetcher=fetcher)
        channel_stats["backfill_ids"] = {
            "requested": len(set(missing_external_ids)),
            "resolved": len(resolved),
            "x_requested": len(x_id_set),
            "awesome_requested": len(awesome_id_set),
            "lab_rss_requested": len(lab_id_set),
            "errors": res_errs,
        }
        for p in resolved:
            bid = strip_version(p["id"])
            if bid in x_id_set:
                merge_paper(p, "x_social")
            if bid in awesome_id_set:
                merge_paper(p, "awesome_feed")
            if bid in lab_id_set:
                merge_paper(p, "lab_rss")
            if bid not in x_id_set and bid not in awesome_id_set and bid not in lab_id_set:
                merge_paper(p, "external_id_backfill")
        if res_errs:
            coverage_gaps.append(f"external id_list backfill errors: {res_errs}")

    candidates = sorted(by_id.values(), key=lambda x: (x.get("published") or "", x["id"]), reverse=True)
    (out_dir / "arxiv_unseen.json").write_text(json.dumps(candidates, ensure_ascii=False, indent=2), encoding="utf-8")
    (out_dir / "hf_daily.json").write_text(json.dumps(hf_papers, ensure_ascii=False, indent=2), encoding="utf-8")
    (out_dir / "awesome_ids.json").write_text(
        json.dumps(awesome_by_source if awesome_by_source else [], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    (out_dir / "lab_feeds.json").write_text(json.dumps(lab_posts, ensure_ascii=False, indent=2), encoding="utf-8")
    x_out_path = out_dir / "x_ids.json"
    if not x_out_path.exists():
        x_out_path.write_text(json.dumps(x_ids, ensure_ascii=False, indent=2), encoding="utf-8")
    elif x_ids_path is not None and x_ids_path.exists() and x_ids_path.resolve() != x_out_path.resolve():
        x_out_path.write_text(x_ids_path.read_text(encoding="utf-8"), encoding="utf-8")

    manifest = {
        "day": day_str,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "lookback_days": lookback_days,
        "cat_cutoff_utc": cat_cutoff.isoformat(),
        "targeted_cutoff_utc": targeted_cutoff.isoformat(),
        "seen_count": len(seen),
        "unseen_candidates": len(candidates),
        "hf_daily_count": len(hf_papers),
        "awesome_recent_count": len(awesome_ids_flat),
        "lab_rss_posts_count": len(lab_posts),
        "x_ids_count": len(x_ids),
        "earliest_candidate_published": min((c["published"] for c in candidates if c.get("published")), default=None),
        "latest_candidate_published": max((c["published"] for c in candidates if c.get("published")), default=None),
        "channels": channel_stats,
        "coverage_gaps": coverage_gaps,
        "complete": len(coverage_gaps) == 0,
    }
    (out_dir / "fetch_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return manifest


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--day", required=True, help="运行日 YYYYMMDD（北京时间）")
    parser.add_argument("--out-dir", type=Path, required=True, help="输出目录")
    parser.add_argument("--lookback-days", type=int, default=7, help="分类分页回溯天数（默认 7 天）")
    parser.add_argument("--targeted-lookback-days", type=int, default=14, help="主题定向查询回溯天数（默认 14 天）")
    parser.add_argument("--updated-lookback-days", type=int, default=3, help="核心主题 v2/v3 更新补扫天数（默认 3 天）")
    parser.add_argument("--hf-days", type=int, default=5, help="HF Daily 回溯天数（默认 5 天）")
    parser.add_argument("--lab-rss-days", type=int, default=7, help="实验室官方 RSS 回溯天数（默认 7 天）")
    parser.add_argument("--no-community-feeds", action="store_true", help="跳过 Awesome 与实验室 RSS 通道")
    parser.add_argument("--page-size", type=int, default=200, help="arXiv API 单页条数（默认 200）")
    parser.add_argument("--max-items-per-cat", type=int, default=4000, help="单分类最大翻页上限（默认 4000）")
    parser.add_argument("--extra-ids", type=Path, help="可选外部 arXiv ID / Awesome 清单 JSON")
    parser.add_argument("--x-ids", type=Path, help="可选 Twitter/X 线索提取到的 arXiv ID 清单 JSON")
    parser.add_argument("--allow-partial", action="store_true", help="允许存在覆盖缺口时仍返回 0")
    args = parser.parse_args(argv)

    manifest = run_fetch(
        day_str=args.day,
        out_dir=args.out_dir,
        lookback_days=args.lookback_days,
        targeted_lookback_days=args.targeted_lookback_days,
        updated_lookback_days=args.updated_lookback_days,
        hf_days=args.hf_days,
        lab_rss_days=args.lab_rss_days,
        enable_community_feeds=not args.no_community_feeds,
        page_size=args.page_size,
        max_items_per_cat=args.max_items_per_cat,
        extra_ids_path=args.extra_ids,
        x_ids_path=args.x_ids,
    )
    print(
        f"[FETCH] day={manifest['day']} unseen={manifest['unseen_candidates']} "
        f"hf={manifest['hf_daily_count']} window={manifest['earliest_candidate_published']}..{manifest['latest_candidate_published']} "
        f"gaps={len(manifest['coverage_gaps'])}"
    )
    for gap in manifest["coverage_gaps"]:
        print(f"  [GAP] {gap}", file=sys.stderr)
    if manifest["coverage_gaps"] and not args.allow_partial:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
