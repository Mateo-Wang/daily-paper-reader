"""Weekly Physical AI & Autonomous Driving Research Survey Builder.

Provides three deterministic subcommands for the weekly survey automation:
  - collect: Gather & deduplicate all admitted daily papers and watchlist candidates
             within a 7-day (or seamless auto-continued) window into a structured bundle JSON.
  - build:   Render a self-contained interactive HTML weekly survey with verified
             in-site jump links (`../../#/<route>`), enforce 100% paper coverage &
             0 broken links, and atomically register the survey in `docs/surveys/index.json`.
  - verify:  Standalone coverage, link integrity, and formatting verifier.
"""
from __future__ import annotations

import argparse
from datetime import date, datetime, timedelta, timezone
import html
import json
import os
from pathlib import Path
import re
import tempfile
from typing import Any
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
DOCS_DIR = ROOT / "docs"
SURVEYS_DIR = DOCS_DIR / "surveys"
SURVEYS_INDEX = SURVEYS_DIR / "index.json"
CANDIDATES_INDEX = DOCS_DIR / "candidates" / "index.json"
ZONE = ZoneInfo("Asia/Shanghai")

ARXIV_ID_RE = re.compile(r"\b(\d{4}\.\d{4,5})(?:v\d+)?\b")
INLINE_CITE_RE = re.compile(r"\[\[([^\[\]]+)\]\]")
MD_BOLD_RE = re.compile(r"\*\*([^\*\n]+?)\*\*")
MD_CODE_RE = re.compile(r"`([^`\n]+?)`")
SITE_ROUTE_RE = re.compile(r'href="\.\./\.\./#/([0-9]{6}/[0-9]{2}/[^"#]+)"')


def normalize_paper_id(raw_id: Any = "", url: Any = "") -> str:
    for candidate in (str(raw_id or "").strip(), str(url or "").strip()):
        if not candidate:
            continue
        match = ARXIV_ID_RE.search(candidate)
        if match:
            return match.group(1)
    text = str(raw_id or "").strip()
    if text:
        return re.sub(r"v\d+$", "", text)
    return ""


def atomic_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        os.replace(tmp_name, path)
    except Exception:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def _parse_iso_date(raw: str) -> date:
    token = str(raw or "").strip()
    if re.fullmatch(r"\d{8}", token):
        return date(int(token[:4]), int(token[4:6]), int(token[6:8]))
    return date.fromisoformat(token)


def resolve_window(
    *,
    end_day: str | None = None,
    start_day: str | None = None,
    days: int = 7,
    auto_window: bool = False,
    surveys_index_path: Path = SURVEYS_INDEX,
) -> tuple[date, date]:
    end_dt = _parse_iso_date(end_day) if end_day else datetime.now(ZONE).date()
    if start_day:
        start_dt = _parse_iso_date(start_day)
        if start_dt > end_dt:
            raise ValueError(f"start_day ({start_dt}) cannot be after end_day ({end_dt})")
        return start_dt, end_dt

    if auto_window and surveys_index_path.exists():
        try:
            idx = json.loads(surveys_index_path.read_text(encoding="utf-8"))
            for item in idx.get("surveys", []):
                prev_end = item.get("window_end")
                if prev_end:
                    prev_end_dt = _parse_iso_date(prev_end)
                    candidate_start = prev_end_dt + timedelta(days=1)
                    if candidate_start <= end_dt and (end_dt - candidate_start).days <= 13:
                        return candidate_start, end_dt
                    break
        except Exception:
            pass

    start_dt = end_dt - timedelta(days=max(1, days) - 1)
    return start_dt, end_dt


def _parse_front_matter(md_text: str) -> tuple[dict[str, Any], str]:
    if not md_text.startswith("---"):
        return {}, md_text
    parts = md_text.split("---", 2)
    if len(parts) < 3:
        return {}, md_text
    raw_fm, body = parts[1], parts[2]
    meta: dict[str, Any] = {}
    for line in raw_fm.splitlines():
        if ":" not in line:
            continue
        key, _, val = line.partition(":")
        key = key.strip()
        val = val.strip()
        if not key:
            continue
        if (val.startswith('"') and val.endswith('"')) or (val.startswith("[") and val.endswith("]")) or (val.startswith("{") and val.endswith("}")):
            try:
                meta[key] = json.loads(val)
                continue
            except Exception:
                pass
        meta[key] = val.strip('"').strip("'")
    return meta, body


def _extract_sections(body: str) -> dict[str, str]:
    heading_map = {
        "## 二、研究动机": "motivation",
        "## 三、核心创新与方法": "method",
        "## 四、与相关工作的区别": "related",
        "## 五、关键实验结果": "experiments",
        "## 六、局限与研究启发": "limitations",
    }
    matches = list(re.finditer(r"(?m)^## .+$", body))
    result: dict[str, str] = {}
    for idx, match in enumerate(matches):
        heading = match.group(0).strip()
        key = heading_map.get(heading)
        if not key:
            continue
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(body)
        result[key] = body[start:end].strip()
    return result


def collect_weekly_bundle(
    *,
    docs_dir: Path = DOCS_DIR,
    candidates_index_path: Path = CANDIDATES_INDEX,
    surveys_index_path: Path = SURVEYS_INDEX,
    start_day: str | None = None,
    end_day: str | None = None,
    days: int = 7,
    auto_window: bool = False,
) -> dict[str, Any]:
    start_dt, end_dt = resolve_window(
        end_day=end_day,
        start_day=start_day,
        days=days,
        auto_window=auto_window,
        surveys_index_path=surveys_index_path,
    )
    dates: list[str] = []
    cur = start_dt
    while cur <= end_dt:
        dates.append(cur.isoformat())
        cur += timedelta(days=1)

    admitted_by_id: dict[str, dict[str, Any]] = {}
    for iso_day in dates:
        day_token = iso_day.replace("-", "")
        day_dir = docs_dir / day_token[:6] / day_token[6:]
        meta_path = day_dir / "papers.meta.json"
        if not meta_path.exists():
            continue
        meta_data = json.loads(meta_path.read_text(encoding="utf-8"))
        state_evidence: dict[str, str] = {}
        state_path = day_dir / "_daily_state.json"
        if state_path.exists():
            state_data = json.loads(state_path.read_text(encoding="utf-8"))
            for bucket in ("deep", "quick"):
                for entry in state_data.get(bucket, []):
                    if isinstance(entry, dict) and entry.get("route"):
                        state_evidence[entry["route"]] = str(entry.get("evidence") or "").strip()

        for item in meta_data.get("papers", []):
            route = str(item.get("route") or item.get("paper_id") or "").strip().lstrip("/")
            if not route:
                continue
            md_path = docs_dir / f"{route}.md"
            fm: dict[str, Any] = {}
            sections: dict[str, str] = {}
            if md_path.exists():
                fm, body = _parse_front_matter(md_path.read_text(encoding="utf-8"))
                sections = _extract_sections(body)
            norm_id = normalize_paper_id(fm.get("paper_id") or item.get("id") or route, item.get("source_url") or "")
            if not norm_id:
                norm_id = route.split("/")[-1]
            display_tags = fm.get("display_tags") or item.get("display_tags") or []
            if isinstance(display_tags, str):
                display_tags = [t.strip() for t in display_tags.split(",") if t.strip()]
            affiliations = fm.get("affiliations") or []
            if isinstance(affiliations, str):
                affiliations = [affiliations]
            score_raw = item.get("score") if item.get("score") is not None else fm.get("score", 0.0)
            try:
                score = float(score_raw)
            except (TypeError, ValueError):
                score = 0.0
            record = {
                "id": norm_id,
                "date": iso_day,
                "title": str(fm.get("title") or item.get("title") or "").strip(),
                "title_zh": str(fm.get("title_zh") or "").strip(),
                "affiliations": affiliations,
                "score": score,
                "intake_tier": str(item.get("intake_tier") or fm.get("intake_tier") or "regular_intake"),
                "display_tags": list(display_tags),
                "route": route,
                "site_href": f"../../#/{route}",
                "pdf_url": str(fm.get("pdf") or f"https://arxiv.org/pdf/{norm_id}.pdf").strip(),
                "source_url": str(item.get("source_url") or fm.get("source_url") or f"https://arxiv.org/abs/{norm_id}").strip(),
                "tldr": str(fm.get("tldr") or "").strip(),
                "sidebar_summary": state_evidence.get(route) or str(fm.get("tldr") or "").strip(),
                "sections": sections,
            }
            existing = admitted_by_id.get(norm_id)
            if existing is None or record["score"] >= existing["score"]:
                admitted_by_id[norm_id] = record

    admitted = sorted(
        admitted_by_id.values(),
        key=lambda p: (p["score"], p["date"], p["id"]),
        reverse=True,
    )

    candidates_by_id: dict[str, dict[str, Any]] = {}
    date_set = set(dates)
    if candidates_index_path.exists():
        cand_data = json.loads(candidates_index_path.read_text(encoding="utf-8"))
        for day_block in cand_data.get("days", []):
            iso_day = str(day_block.get("date") or "").strip()
            if iso_day not in date_set:
                continue
            for item in day_block.get("items", []):
                norm_id = normalize_paper_id(item.get("id"), item.get("url"))
                if not norm_id or norm_id in admitted_by_id:
                    continue
                rec = {
                    "id": norm_id,
                    "date": iso_day,
                    "title": str(item.get("title") or "").strip(),
                    "summary": str(item.get("summary") or "").strip(),
                    "url": str(item.get("url") or "").strip(),
                    "tag": str(item.get("tag") or "General / Foundation").strip(),
                }
                if norm_id not in candidates_by_id or iso_day > candidates_by_id[norm_id]["date"]:
                    candidates_by_id[norm_id] = rec

    candidates = sorted(
        candidates_by_id.values(),
        key=lambda c: (c["date"], c["id"]),
        reverse=True,
    )

    tag_counts: dict[str, int] = {}
    for p in admitted:
        for tag in p.get("display_tags", []):
            tag_counts[tag] = tag_counts.get(tag, 0) + 1
    for c in candidates:
        tag = c.get("tag") or "General / Foundation"
        tag_counts[tag] = tag_counts.get(tag, 0) + 1

    return {
        "window_start": start_dt.isoformat(),
        "window_end": end_dt.isoformat(),
        "dates": dates,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "admitted_count": len(admitted),
        "candidate_count": len(candidates),
        "total_count": len(admitted) + len(candidates),
        "tag_counts": dict(sorted(tag_counts.items(), key=lambda kv: (-kv[1], kv[0]))),
        "admitted": admitted,
        "candidates": candidates,
    }


def _render_inline_markup(
    text: str,
    admitted_map: dict[str, dict[str, Any]],
    candidate_map: dict[str, dict[str, Any]],
    *,
    strict_citations: bool = True,
) -> str:
    """Escape text safely, resolve [[Label|id]] or [[id]] citations to .paper-link, and convert **bold** / `code`."""
    tokens: list[str] = []

    def stash(raw_html: str) -> str:
        idx = len(tokens)
        tokens.append(raw_html)
        return f"\x00TOK{idx}\x00"

    def replace_cite(match: re.Match[str]) -> str:
        inner = match.group(1).strip()
        if "|" in inner:
            label, raw_id = [part.strip() for part in inner.split("|", 1)]
        else:
            raw_id = inner
            label = inner
        pid = normalize_paper_id(raw_id) or raw_id
        if pid in admitted_map:
            p = admitted_map[pid]
            display = label if "|" in inner else (p.get("title") or pid)
            score_val = p.get("score")
            score_txt = f"{score_val:g}" if isinstance(score_val, (int, float)) else str(score_val or "")
            tip = f"{p['title']}（评分 {score_txt} · 点击查看站内精读）"
            return stash(
                f'<a class="paper-link" href="{html.escape(p["site_href"], quote=True)}" '
                f'target="_blank" rel="noopener noreferrer" data-paper-id="{html.escape(pid, quote=True)}" '
                f'title="{html.escape(tip, quote=True)}">{html.escape(display)}</a>'
            )
        if pid in candidate_map:
            c = candidate_map[pid]
            display = label if "|" in inner else (c.get("title") or pid)
            tip = f"{c['title']}（高质量候选 · 点击查看原文）"
            return stash(
                f'<a class="paper-link" href="{html.escape(c["url"], quote=True)}" '
                f'target="_blank" rel="noopener noreferrer" data-paper-id="{html.escape(pid, quote=True)}" '
                f'title="{html.escape(tip, quote=True)}">{html.escape(display)}</a>'
            )
        if strict_citations:
            raise ValueError(f"Unknown paper_id in citation: {raw_id}")
        return html.escape(label)

    working = INLINE_CITE_RE.sub(replace_cite, str(text or ""))
    working = html.escape(working)
    working = MD_BOLD_RE.sub(r"<strong>\1</strong>", working)
    working = MD_CODE_RE.sub(r"<code>\1</code>", working)
    for idx, snippet in enumerate(tokens):
        working = working.replace(f"\x00TOK{idx}\x00", snippet)
    return working


def _slug_id(raw: str, fallback: str) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9_-]+", "-", str(raw or "").strip()).strip("-").lower()
    return cleaned or fallback


def _short_theme_label(theme: dict[str, Any], idx: int) -> str:
    explicit = str(theme.get("short_title") or "").strip()
    if explicit:
        return explicit
    title = re.sub(r"^\d+\.\s*", "", str(theme.get("title") or f"专题 {idx}").strip())
    short = re.split(r"[：:]", title, maxsplit=1)[0].strip()
    return short or f"专题 {idx}"


def _render_table(
    table_obj: Any,
    admitted_map: dict[str, dict[str, Any]],
    candidate_map: dict[str, dict[str, Any]],
) -> str:
    if not isinstance(table_obj, dict):
        return ""
    headers = table_obj.get("headers") or []
    rows = table_obj.get("rows") or []
    if not headers or not rows:
        return ""
    ths = "".join(f"<th>{html.escape(str(h))}</th>" for h in headers)
    trs = "".join(
        "<tr>"
        + "".join(f"<td>{_render_inline_markup(str(cell), admitted_map, candidate_map)}</td>" for cell in row)
        + "</tr>"
        for row in rows
    )
    return f'<div class="table-wrap"><table class="data-table"><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table></div>'


def _render_theme_body(
    theme: dict[str, Any],
    admitted_map: dict[str, dict[str, Any]],
    candidate_map: dict[str, dict[str, Any]],
) -> str:
    parts: list[str] = []
    subsections = theme.get("subsections") or []
    if subsections:
        for sub in subsections:
            if not isinstance(sub, dict):
                continue
            heading = str(sub.get("heading") or sub.get("title") or "").strip()
            if heading:
                parts.append(f'<h3 class="md-h3">{html.escape(heading)}</h3>')
            for par in sub.get("paragraphs") or []:
                text = str(par).strip()
                if text:
                    parts.append(f"<p>{_render_inline_markup(text, admitted_map, candidate_map)}</p>")
            bullets = [str(x).strip() for x in (sub.get("bullets") or []) if str(x).strip()]
            if bullets:
                items = "".join(f"<li>{_render_inline_markup(x, admitted_map, candidate_map)}</li>" for x in bullets)
                parts.append(f'<ul class="md-list">{items}</ul>')
            ordered = [str(x).strip() for x in (sub.get("ordered_list") or []) if str(x).strip()]
            if ordered:
                items = "".join(f"<li>{_render_inline_markup(x, admitted_map, candidate_map)}</li>" for x in ordered)
                parts.append(f'<ol class="md-list">{items}</ol>')
    for par in theme.get("prose_paragraphs") or []:
        text = str(par).strip()
        if not text:
            continue
        if text.startswith("### "):
            parts.append(f'<h3 class="md-h3">{html.escape(text[4:].strip())}</h3>')
        else:
            parts.append(f"<p>{_render_inline_markup(text, admitted_map, candidate_map)}</p>")
    return "\n".join(parts)


def render_weekly_html(bundle: dict[str, Any], content: dict[str, Any], *, allow_unassigned: bool = False) -> str:
    admitted = bundle.get("admitted", [])
    candidates = bundle.get("candidates", [])
    admitted_map = {p["id"]: p for p in admitted}
    candidate_map = {c["id"]: c for c in candidates}

    themes = content.get("themes") or []
    if not themes:
        raise ValueError("content.json must contain at least one theme in 'themes'.")

    assigned_admitted: set[str] = set()
    assigned_candidates: set[str] = set()
    for theme in themes:
        for pid in theme.get("admitted_ids", []):
            norm = normalize_paper_id(pid) or str(pid).strip()
            if norm in admitted_map:
                assigned_admitted.add(norm)
        for cid in theme.get("candidate_ids", []):
            norm = normalize_paper_id(cid) or str(cid).strip()
            if norm in candidate_map:
                assigned_candidates.add(norm)

    missing_admitted = [p["id"] for p in admitted if p["id"] not in assigned_admitted]
    missing_candidates = [c["id"] for c in candidates if c["id"] not in assigned_candidates]
    if (missing_admitted or missing_candidates) and not allow_unassigned:
        raise ValueError(
            f"Unassigned papers in themes: admitted={missing_admitted[:10]} (total {len(missing_admitted)}), "
            f"candidates={missing_candidates[:10]} (total {len(missing_candidates)})."
        )

    win_start = bundle["window_start"]
    win_end = bundle["window_end"]
    short_end = win_end[5:] if len(win_end) == 10 and win_end[:4] == win_start[:4] else win_end
    window_label = f"{win_start} ~ {short_end}"
    admitted_count = int(bundle.get("admitted_count", len(admitted)))
    candidate_count = int(bundle.get("candidate_count", len(candidates)))
    total_count = int(bundle.get("total_count", admitted_count + candidate_count))

    page_title = str(
        content.get("title") or f"{window_label} Physical AI 与自动驾驶周度研究综述"
    ).strip()
    subtitle = str(
        content.get("subtitle")
        or (
            f"汇总本周 {admitted_count} 篇入库精读与 {candidate_count} 篇高质量候选的核心进展、"
            "关键实验结果与适用边界。全文采用纯文字排版，约 15–18 分钟读完，文中论文名均可点击跳转站内精读页或原文。"
        )
    ).strip()

    chapters: list[dict[str, str]] = []

    # Chapter 1: Overview (with at most 1 summary table)
    overview_parts = [
        f"<p>{_render_inline_markup(par, admitted_map, candidate_map)}</p>"
        for par in (content.get("overview_paragraphs") or [])
        if str(par).strip()
    ]
    overview_table_html = _render_table(content.get("overview_table"), admitted_map, candidate_map)
    if overview_table_html:
        overview_parts.append(overview_table_html)
    chapters.append({
        "id": "ch1",
        "nav": str(content.get("overview_nav") or "第 1 章 · 本周概览").strip(),
        "title": str(content.get("overview_title") or "1. 本周研究概览").strip(),
        "sub": str(
            content.get("overview_subtitle")
            or f"{win_start} 至 {short_end} · {admitted_count} 篇入库精读与 {candidate_count} 篇候选的核心进展"
        ).strip(),
        "body": "\n".join(overview_parts),
    })

    # Chapters 2..N+1: Pure-prose thematic sections (no card grids, pills, or redundant tables)
    for idx, theme in enumerate(themes, 1):
        ch_num = idx + 1
        ch_id = f"ch{ch_num}"
        raw_title = re.sub(r"^\d+\.\s*", "", str(theme.get("title") or f"专题 {idx}").strip())
        short_label = _short_theme_label(theme, idx)
        nav_label = str(theme.get("nav") or f"第 {ch_num} 章 · {short_label}").strip()
        sub_text = str(theme.get("subtitle") or theme.get("sub") or "").strip()
        chapters.append({
            "id": ch_id,
            "nav": nav_label,
            "title": f"{ch_num}. {raw_title}",
            "sub": sub_text,
            "body": _render_theme_body(theme, admitted_map, candidate_map),
        })

    # Final Chapter: Top picks + Engineering takeaways (clean lists, no card grids)
    top_picks = content.get("top_picks") or []
    takeaways = [str(item).strip() for item in (content.get("takeaways") or []) if str(item).strip()]
    if top_picks or takeaways:
        last_num = len(chapters) + 1
        closing_parts: list[str] = []
        top_items: list[str] = []
        for pick in top_picks:
            if isinstance(pick, str):
                text = pick.strip()
                if text:
                    top_items.append(f"<li>{_render_inline_markup(text, admitted_map, candidate_map)}</li>")
            elif isinstance(pick, dict):
                pid = normalize_paper_id(pick.get("id")) or str(pick.get("id") or "").strip()
                p = admitted_map.get(pid)
                if not p:
                    continue
                label = str(pick.get("label") or p.get("title") or pid).strip()
                headline = str(pick.get("headline") or p.get("sidebar_summary") or "").strip()
                why = str(pick.get("why_read") or "").strip()
                detail = headline
                if why and why not in headline:
                    detail = f"{headline} {why}".strip() if headline.endswith(("。", ".", "！", "!", "？", "?")) else f"{headline}；{why}".strip("；")
                item_markup = f"**[[{label}|{pid}]]**：{detail}" if detail else f"**[[{label}|{pid}]]**"
                top_items.append(f"<li>{_render_inline_markup(item_markup, admitted_map, candidate_map)}</li>")
        sub_idx = 1
        if top_items:
            closing_parts.append(f'<h3 class="md-h3">{last_num}.{sub_idx} 本周必读 Top {len(top_items)}</h3>')
            closing_parts.append(f'<ol class="md-list">{"".join(top_items)}</ol>')
            sub_idx += 1
        if takeaways:
            closing_parts.append(f'<h3 class="md-h3">{last_num}.{sub_idx} 工程建议</h3>')
            ul_items = "".join(f"<li>{_render_inline_markup(item, admitted_map, candidate_map)}</li>" for item in takeaways)
            closing_parts.append(f'<ul class="md-list">{ul_items}</ul>')
        chapters.append({
            "id": f"ch{last_num}",
            "nav": str(content.get("closing_nav") or f"第 {last_num} 章 · 必读清单与建议").strip(),
            "title": str(content.get("closing_title") or f"{last_num}. 本周必读 Top {len(top_items) or 10} 与工程建议").strip(),
            "sub": str(
                content.get("closing_subtitle")
                or f"时间有限时优先阅读以下 {len(top_items)} 篇，并汇总可直接落地的实践结论"
            ).strip(),
            "body": "\n".join(closing_parts),
        })

    # Single collapsed appendix table covering 100% of admitted + candidate papers
    app_rows: list[str] = []
    theme_labels_ordered: list[str] = []
    seen_admitted_in_appendix: set[str] = set()
    seen_candidates_in_appendix: set[str] = set()

    def _append_admitted_row(p: dict[str, Any], tlabel: str) -> None:
        pid = p["id"]
        if pid in seen_admitted_in_appendix:
            return
        seen_admitted_in_appendix.add(pid)
        t_en = html.escape(p["title"])
        sub = html.escape(p.get("title_zh") or p.get("sidebar_summary") or p.get("tldr") or "")
        href = html.escape(p["site_href"], quote=True)
        pdf = html.escape(p.get("pdf_url") or p.get("source_url") or "", quote=True)
        score = f"{p['score']:.2f}" if isinstance(p.get("score"), (int, float)) else str(p.get("score") or "")
        search_txt = html.escape(
            f"{pid} {p['title']} {p.get('title_zh', '')} {tlabel} {p.get('tldr', '')} {p.get('sidebar_summary', '')}".lower(),
            quote=True,
        )
        app_rows.append(
            f'<tr data-kind="admitted" data-theme="{html.escape(tlabel, quote=True)}" '
            f'data-paper-id="{html.escape(pid, quote=True)}" data-q="{search_txt}">'
            f'<td><strong>精读</strong> · {score}</td>'
            f'<td>{html.escape(tlabel)}</td>'
            f'<td><a class="paper-link" href="{href}" target="_blank" rel="noopener noreferrer" '
            f'data-paper-id="{html.escape(pid, quote=True)}">{t_en}</a>'
            f'<div class="row-sub">{sub}</div></td>'
            f'<td><a href="{href}" target="_blank" rel="noopener noreferrer">精读</a>'
            + (f' · <a href="{pdf}" target="_blank" rel="noopener noreferrer">PDF</a>' if pdf else "")
            + "</td></tr>"
        )

    def _append_candidate_row(c: dict[str, Any], tlabel: str) -> None:
        cid = c["id"]
        if cid in seen_candidates_in_appendix:
            return
        seen_candidates_in_appendix.add(cid)
        t_en = html.escape(c["title"])
        summ = html.escape(c.get("summary") or "")
        href = html.escape(c["url"], quote=True)
        search_txt = html.escape(f"{cid} {c['title']} {c.get('summary', '')} {tlabel}".lower(), quote=True)
        app_rows.append(
            f'<tr data-kind="candidate" data-theme="{html.escape(tlabel, quote=True)}" '
            f'data-paper-id="{html.escape(cid, quote=True)}" data-q="{search_txt}">'
            f'<td>候选</td>'
            f'<td>{html.escape(tlabel)}</td>'
            f'<td><a class="paper-link" href="{href}" target="_blank" rel="noopener noreferrer" '
            f'data-paper-id="{html.escape(cid, quote=True)}">{t_en}</a>'
            f'<div class="row-sub">{summ}</div></td>'
            f'<td><a href="{href}" target="_blank" rel="noopener noreferrer">原文</a></td></tr>'
        )

    for idx, theme in enumerate(themes, 1):
        tlabel = _short_theme_label(theme, idx)
        if tlabel not in theme_labels_ordered:
            theme_labels_ordered.append(tlabel)
        for raw_pid in theme.get("admitted_ids", []):
            pid = normalize_paper_id(raw_pid) or str(raw_pid).strip()
            if pid in admitted_map:
                _append_admitted_row(admitted_map[pid], tlabel)
        for raw_cid in theme.get("candidate_ids", []):
            cid = normalize_paper_id(raw_cid) or str(raw_cid).strip()
            if cid in candidate_map:
                _append_candidate_row(candidate_map[cid], tlabel)

    # Guarantee 100% inclusion in appendix even when allow_unassigned=True
    for p in admitted:
        if p["id"] not in seen_admitted_in_appendix:
            fallback_label = (p.get("display_tags") or ["其他方向"])[0]
            if fallback_label not in theme_labels_ordered:
                theme_labels_ordered.append(fallback_label)
            _append_admitted_row(p, fallback_label)
    for c in candidates:
        if c["id"] not in seen_candidates_in_appendix:
            fallback_label = c.get("tag") or "其他方向"
            if fallback_label not in theme_labels_ordered:
                theme_labels_ordered.append(fallback_label)
            _append_candidate_row(c, fallback_label)

    theme_options = "".join(
        f'<option value="{html.escape(tlabel, quote=True)}">{html.escape(tlabel)}</option>'
        for tlabel in theme_labels_ordered
    )

    appendix_html = (
        '<section class="chapter-section" id="appA">\n'
        '  <div class="chapter-header">\n'
        '    <div class="chapter-header-text">\n'
        f'      <h2 class="chapter-title">附录 · 本周全量文献索引（{admitted_count} 篇精读 + {candidate_count} 篇候选）</h2>\n'
        '      <p class="chapter-sub">默认折叠保持正文清爽；需要查阅某篇具体论文时展开检索即可直达站内精读或原文</p>\n'
        '    </div>\n'
        '  </div>\n'
        '  <details class="deep-dive">\n'
        '    <summary class="deep-dive-summary">\n'
        '      <span class="dd-badge">全量索引</span>\n'
        f'      <span class="dd-title">展开本周全部 {total_count} 篇论文可检索总表（支持关键词、精读/候选与专题筛选）</span>\n'
        '      <span class="dd-chevron">&#9662;</span>\n'
        '    </summary>\n'
        '    <div class="deep-dive-body">\n'
        '      <div class="explorer-controls">\n'
        '        <input class="explorer-input" id="paperSearch" type="search" placeholder="搜索论文标题、编号或关键词..." />\n'
        '        <select class="explorer-select" id="kindFilter">\n'
        f'          <option value="all">全部（{total_count}）</option>\n'
        f'          <option value="admitted">仅入库精读（{admitted_count}）</option>\n'
        f'          <option value="candidate">仅高质量候选（{candidate_count}）</option>\n'
        '        </select>\n'
        '        <select class="explorer-select" id="themeFilter">\n'
        '          <option value="all">全部专题</option>\n'
        f'          {theme_options}\n'
        '        </select>\n'
        f'        <span class="filter-count" id="filterCount">显示 {total_count} / {total_count} 篇</span>\n'
        '      </div>\n'
        '      <div class="table-wrap">\n'
        '        <table class="data-table">\n'
        '          <thead><tr><th>类型</th><th>专题</th><th>论文与简介</th><th>链接</th></tr></thead>\n'
        f'          <tbody id="allPapersBody">{"".join(app_rows)}</tbody>\n'
        '        </table>\n'
        '      </div>\n'
        '    </div>\n'
        '  </details>\n'
        '</section>'
    )

    nav_items: list[str] = []
    chapter_sections: list[str] = []
    chapter_ids: list[str] = []
    for ch in chapters:
        cid = ch["id"]
        chapter_ids.append(cid)
        nav_items.append(
            f'<a class="nav-item" href="#{cid}" data-id="{cid}" onclick="navClick(event, \'{cid}\')">'
            f'<span class="nav-dot" id="dot-{cid}"></span>'
            f'<span class="nav-label">{html.escape(ch["nav"])}</span></a>'
        )
        sub_html = f'\n      <p class="chapter-sub">{html.escape(ch["sub"])}</p>' if ch["sub"] else ""
        chapter_sections.append(
            f'<section class="chapter-section" id="{cid}">\n'
            '  <div class="chapter-header">\n'
            '    <div class="chapter-header-text">\n'
            f'      <h2 class="chapter-title">{html.escape(ch["title"])}</h2>{sub_html}\n'
            '    </div>\n'
            f'    <button class="mark-read-btn" data-chapter="{cid}" onclick="toggleChapterRead(\'{cid}\')">○ 标记已读</button>\n'
            '  </div>\n'
            '  <div class="chapter-content">\n'
            f'{ch["body"]}\n'
            '  </div>\n'
            '</section>'
        )

    nav_items.append(
        '<a class="nav-item" href="#appA" data-id="appA" onclick="navClick(event, \'appA\')">'
        '<span class="nav-dot" id="dot-appA"></span>'
        f'<span class="nav-label">附录 · 全量 {total_count} 篇索引</span></a>'
    )

    sections_joined = "\n".join(chapter_sections) + "\n" + appendix_html
    storage_key = f"dpr.weekly.read.{win_start.replace('-', '')}"
    chapter_ids_js = json.dumps(chapter_ids, ensure_ascii=False)

    html_doc = f"""<!DOCTYPE html>
<html lang="zh-CN" data-theme="light">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>{html.escape(page_title)} · Daily Paper Reader</title>
<script>
(function(){{
  try {{
    var saved = localStorage.getItem('dpr.theme.v1');
    var dark = saved === 'dark' || (!saved && matchMedia('(prefers-color-scheme: dark)').matches);
    document.documentElement.setAttribute('data-theme', dark ? 'dark' : 'light');
  }} catch(_) {{}}
}})();
</script>
<style>
:root {{
  --bg-page: #f8f9fc;
  --bg-surface: #ffffff;
  --bg-subtle: #f1f5f9;
  --bg-hover: #e8eef7;
  --text-primary: #0f172a;
  --text-secondary: #334155;
  --text-muted: #64748b;
  --border: #e2e8f0;
  --border-strong: #cbd5e1;
  --accent: #2563eb;
  --accent-soft: rgba(37,99,235,0.10);
  --success: #059669;
  --success-soft: rgba(5,150,105,0.10);
  --shadow-sm: 0 1px 3px rgba(15,23,42,0.06);
  --shadow-md: 0 6px 20px rgba(15,23,42,0.08);
  --sidebar-w: 264px;
  --topbar-h: 56px;
}}
[data-theme="dark"] {{
  --bg-page: #0b1120;
  --bg-surface: #111827;
  --bg-subtle: #1e293b;
  --bg-hover: #273549;
  --text-primary: #f1f5f9;
  --text-secondary: #cbd5e1;
  --text-muted: #94a3b8;
  --border: #1e293b;
  --border-strong: #334155;
  --accent: #60a5fa;
  --accent-soft: rgba(96,165,250,0.14);
  --success: #34d399;
  --success-soft: rgba(52,211,153,0.13);
  --shadow-sm: 0 1px 4px rgba(0,0,0,0.3);
  --shadow-md: 0 8px 24px rgba(0,0,0,0.45);
}}
* {{ box-sizing: border-box; }}
html {{ scroll-behavior: smooth; font-size: 15.5px; }}
body {{
  margin: 0;
  font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Segoe UI", Roboto, sans-serif;
  background: var(--bg-page);
  color: var(--text-primary);
  line-height: 1.8;
  -webkit-font-smoothing: antialiased;
}}
.topbar {{
  position: fixed; top: 0; left: 0; right: 0; height: var(--topbar-h);
  background: var(--bg-surface); border-bottom: 1px solid var(--border);
  display: flex; align-items: center; justify-content: space-between;
  padding: 0 20px; z-index: 100; box-shadow: var(--shadow-sm); gap: 12px;
}}
.topbar-left {{ display: flex; align-items: center; gap: 12px; min-width: 0; }}
.brand {{ font-weight: 800; font-size: 0.98rem; color: var(--text-primary); white-space: nowrap; display: flex; align-items: center; gap: 8px; }}
.brand-pill {{ font-size: 0.72rem; font-weight: 700; padding: 2px 8px; border-radius: 99px; background: var(--accent-soft); color: var(--accent); }}
.topbar-links {{ display: flex; align-items: center; gap: 14px; font-size: 0.84rem; }}
.topbar-links a {{ color: var(--text-muted); text-decoration: none; }}
.topbar-links a:hover {{ color: var(--text-primary); }}
.topbar-actions {{ display: flex; align-items: center; gap: 8px; }}
.btn {{
  border: 1px solid var(--border-strong); background: var(--bg-surface);
  color: var(--text-primary); border-radius: 8px; padding: 5px 11px;
  font-size: 0.8rem; font-weight: 600; cursor: pointer; white-space: nowrap;
}}
.btn:hover {{ background: var(--bg-hover); border-color: var(--accent); }}
.menu-toggle {{ display: none; }}
.sidebar {{
  position: fixed; top: var(--topbar-h); left: 0; bottom: 0; width: var(--sidebar-w);
  background: var(--bg-surface); border-right: 1px solid var(--border);
  overflow-y: auto; padding: 16px 14px 40px; z-index: 90; transition: transform 0.22s ease;
}}
.progress-card {{
  background: var(--bg-subtle); border: 1px solid var(--border);
  border-radius: 10px; padding: 12px; margin-bottom: 14px;
}}
.progress-top {{ display: flex; justify-content: space-between; font-size: 0.78rem; font-weight: 700; color: var(--text-secondary); margin-bottom: 6px; }}
.progress-bar-bg {{ height: 6px; background: var(--border-strong); border-radius: 99px; overflow: hidden; }}
.progress-bar-fill {{ height: 100%; width: 0%; background: linear-gradient(90deg, var(--accent), var(--success)); border-radius: 99px; transition: width 0.3s ease; }}
.nav-group-title {{ font-size: 0.72rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em; color: var(--text-muted); margin: 14px 8px 6px; }}
.nav-item {{
  display: flex; align-items: center; gap: 9px; padding: 8px 10px;
  border-radius: 8px; color: var(--text-secondary); text-decoration: none;
  font-size: 0.85rem; font-weight: 500; transition: all 0.14s; margin-bottom: 2px;
}}
.nav-item:hover {{ background: var(--bg-subtle); color: var(--text-primary); }}
.nav-item.active {{ background: var(--accent-soft); color: var(--accent); font-weight: 700; }}
.nav-dot {{ width: 8px; height: 8px; border-radius: 50%; flex-shrink: 0; border: 2px solid var(--border-strong); }}
.nav-dot.done {{ background: var(--success); border-color: var(--success); }}
.main {{
  margin-left: var(--sidebar-w);
  padding: calc(var(--topbar-h) + 26px) 38px 90px;
  max-width: 1020px;
}}
.hero {{
  background: var(--bg-surface); border: 1px solid var(--border); border-radius: 14px;
  padding: 26px 30px; margin-bottom: 24px; box-shadow: var(--shadow-sm);
}}
.hero h1 {{ margin: 0 0 10px; font-size: 1.65rem; line-height: 1.32; letter-spacing: -0.02em; }}
.hero-desc {{ color: var(--text-secondary); margin: 0 0 12px; font-size: 0.95rem; }}
.hero-meta {{ font-size: 0.84rem; color: var(--text-muted); margin: 0; }}
.chapter-section {{
  background: var(--bg-surface); border: 1px solid var(--border);
  border-radius: 14px; padding: 26px 30px; margin-bottom: 24px;
  box-shadow: var(--shadow-sm); scroll-margin-top: calc(var(--topbar-h) + 16px);
}}
.chapter-header {{
  display: flex; justify-content: space-between; align-items: flex-start;
  gap: 14px; padding-bottom: 14px; margin-bottom: 18px;
  border-bottom: 2px solid var(--border);
}}
.chapter-title {{ margin: 0 0 4px; font-size: 1.34rem; color: var(--text-primary); }}
.chapter-sub {{ margin: 0; font-size: 0.86rem; color: var(--text-muted); }}
.mark-read-btn {{
  flex-shrink: 0; border: 1px solid var(--border-strong); background: var(--bg-subtle);
  color: var(--text-secondary); border-radius: 99px; padding: 5px 13px;
  font-size: 0.78rem; font-weight: 700; cursor: pointer;
}}
.mark-read-btn.done {{ background: var(--success-soft); color: var(--success); border-color: var(--success); }}
.md-h3 {{ font-size: 1.12rem; margin: 22px 0 10px; color: var(--text-primary); border-left: 4px solid var(--accent); padding-left: 10px; }}
.md-h3:first-child {{ margin-top: 4px; }}
p {{ margin: 0 0 13px; color: var(--text-secondary); }}
strong {{ color: var(--text-primary); }}
code {{ background: var(--bg-subtle); padding: 1px 5px; border-radius: 5px; font-size: 0.86em; font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
a {{ color: var(--accent); text-decoration: none; }}
a:hover {{ text-decoration: underline; }}
.paper-link {{
  color: inherit;
  text-decoration: none;
  border-bottom: 1.5px dotted var(--accent);
  border-radius: 2px;
  padding: 0 1px;
  transition: color 0.14s, background 0.14s, border-color 0.14s;
}}
.paper-link:hover {{
  color: var(--accent);
  background: var(--accent-soft);
  border-bottom: 1.5px solid var(--accent);
  text-decoration: none;
}}
.paper-link::after {{
  content: "↗";
  font-size: 0.72em;
  vertical-align: super;
  margin-left: 1.5px;
  color: var(--accent);
  opacity: 0.65;
  font-weight: 700;
}}
.paper-link:hover::after {{ opacity: 1; }}
.md-list {{ margin: 8px 0 14px; padding-left: 22px; color: var(--text-secondary); }}
.md-list li {{ margin-bottom: 8px; }}
.table-wrap {{ overflow-x: auto; margin: 16px 0 6px; border-radius: 10px; border: 1px solid var(--border); }}
.data-table {{ width: 100%; border-collapse: collapse; font-size: 0.87rem; }}
.data-table th {{
  background: var(--bg-subtle); color: var(--text-primary);
  text-align: left; padding: 10px 12px; font-weight: 700;
  border-bottom: 2px solid var(--border-strong); white-space: nowrap;
}}
.data-table td {{
  padding: 9px 12px; border-bottom: 1px solid var(--border);
  color: var(--text-secondary); vertical-align: top;
}}
.data-table tr:last-child td {{ border-bottom: none; }}
.data-table tbody tr:hover {{ background: var(--bg-subtle); }}
.row-sub {{ font-size: 0.8rem; color: var(--text-muted); margin-top: 2px; }}
.deep-dive {{
  border: 1px solid var(--border-strong); border-left: 4px solid var(--accent);
  border-radius: 10px; margin: 10px 0 0; background: var(--bg-page); overflow: hidden;
}}
.deep-dive-summary {{
  list-style: none; cursor: pointer; padding: 12px 16px;
  display: flex; align-items: center; gap: 10px;
  background: var(--bg-subtle); font-weight: 700; color: var(--text-primary);
}}
.deep-dive-summary::-webkit-details-marker {{ display: none; }}
.dd-badge {{ font-size: 0.7rem; font-weight: 700; padding: 2px 8px; border-radius: 6px; background: var(--accent); color: #fff; flex-shrink: 0; }}
.dd-title {{ flex: 1; font-size: 0.9rem; }}
.dd-chevron {{ transition: transform 0.2s; color: var(--text-muted); }}
.deep-dive:not([open]) .dd-chevron {{ transform: rotate(-90deg); }}
.deep-dive-body {{ padding: 16px 18px; background: var(--bg-surface); border-top: 1px solid var(--border); }}
.explorer-controls {{ display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 12px; align-items: center; }}
.explorer-input, .explorer-select {{
  padding: 8px 12px; border-radius: 8px; border: 1px solid var(--border-strong);
  background: var(--bg-page); color: var(--text-primary); font-size: 0.85rem;
}}
.explorer-input {{ flex: 1; min-width: 200px; }}
.filter-count {{ font-size: 0.82rem; color: var(--text-muted); }}
@media (max-width: 960px) {{
  .menu-toggle {{ display: inline-flex; }}
  .topbar-links {{ display: none; }}
  .sidebar {{ transform: translateX(-100%); }}
  .sidebar.open {{ transform: translateX(0); box-shadow: var(--shadow-md); }}
  .main {{ margin-left: 0; padding: calc(var(--topbar-h) + 16px) 14px 70px; }}
  .hero, .chapter-section {{ padding: 18px 16px; }}
}}
</style>
</head>
<body>
<header class="topbar">
  <div class="topbar-left">
    <button class="btn menu-toggle" onclick="toggleSidebar()">☰ 目录</button>
    <div class="brand">
      <span>周度研究综述</span>
      <span class="brand-pill">{html.escape(window_label)}</span>
    </div>
    <nav class="topbar-links" aria-label="站内导航">
      <a href="../../#/">首页</a>
      <a href="../../#/research/README">研究脉络</a>
      <a href="../../#/candidates/README">候选库</a>
      <a href="../../#/tutorial/README">综述区</a>
    </nav>
  </div>
  <div class="topbar-actions">
    <button class="btn" id="themeBtn" onclick="toggleTheme()">切换深浅色</button>
  </div>
</header>
<aside class="sidebar" id="sidebar">
  <div class="progress-card">
    <div class="progress-top">
      <span>阅读进度</span>
      <span id="progressText">0 / {len(chapter_ids)} 章</span>
    </div>
    <div class="progress-bar-bg"><div class="progress-bar-fill" id="progressFill"></div></div>
  </div>
  <div class="nav-group-title">本周章节</div>
  <nav id="sideNav">
    {"".join(nav_items)}
  </nav>
</aside>
<main class="main" id="mainContent">
<section class="hero">
  <h1>{html.escape(page_title)}</h1>
  <p class="hero-desc">{html.escape(subtitle)}</p>
  <p class="hero-meta">覆盖窗口：{html.escape(win_start)} 至 {html.escape(win_end)} · {admitted_count} 篇站内精读 + {candidate_count} 篇高质量候选（完整索引见文末折叠附录）</p>
</section>
{sections_joined}
</main>
<script>
const STORAGE_KEY = {json.dumps(storage_key)};
const CHAPTER_IDS = {chapter_ids_js};
let readSet = new Set();
try {{
  const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || '[]');
  if (Array.isArray(saved)) readSet = new Set(saved);
}} catch(_) {{}}
function syncProgress() {{
  CHAPTER_IDS.forEach(id => {{
    const dot = document.getElementById('dot-' + id);
    const btn = document.querySelector('.mark-read-btn[data-chapter="' + id + '"]');
    const done = readSet.has(id);
    if (dot) dot.classList.toggle('done', done);
    if (btn) {{
      btn.classList.toggle('done', done);
      btn.textContent = done ? '✓ 已读' : '○ 标记已读';
    }}
  }});
  const pct = CHAPTER_IDS.length ? Math.round((readSet.size / CHAPTER_IDS.length) * 100) : 0;
  const fill = document.getElementById('progressFill');
  const text = document.getElementById('progressText');
  if (fill) fill.style.width = pct + '%';
  if (text) text.textContent = readSet.size + ' / ' + CHAPTER_IDS.length + ' 章';
}}
function toggleChapterRead(id) {{
  if (readSet.has(id)) readSet.delete(id); else readSet.add(id);
  try {{ localStorage.setItem(STORAGE_KEY, JSON.stringify([...readSet])); }} catch(_) {{}}
  syncProgress();
}}
function toggleSidebar() {{
  document.getElementById('sidebar').classList.toggle('open');
}}
function navClick(e, id) {{
  e.preventDefault();
  const el = document.getElementById(id);
  if (el) el.scrollIntoView({{ behavior: 'smooth' }});
  document.getElementById('sidebar').classList.remove('open');
}}
function toggleTheme() {{
  const cur = document.documentElement.getAttribute('data-theme') === 'dark' ? 'dark' : 'light';
  const next = cur === 'dark' ? 'light' : 'dark';
  document.documentElement.setAttribute('data-theme', next);
  try {{ localStorage.setItem('dpr.theme.v1', next); }} catch(_) {{}}
}}
(function() {{
  const links = Array.from(document.querySelectorAll('#sideNav .nav-item'));
  const secs = links.map(a => document.getElementById(a.dataset.id)).filter(Boolean);
  function onScroll() {{
    const y = window.scrollY + 110;
    let cur = secs[0];
    for (let i = 0; i < secs.length; i++) {{
      if (secs[i].offsetTop <= y) cur = secs[i];
    }}
    links.forEach(a => a.classList.toggle('active', cur && a.dataset.id === cur.id));
  }}
  window.addEventListener('scroll', onScroll, {{ passive: true }});
  onScroll();
}})();
(function() {{
  const search = document.getElementById('paperSearch');
  const kind = document.getElementById('kindFilter');
  const theme = document.getElementById('themeFilter');
  const count = document.getElementById('filterCount');
  const rows = Array.from(document.querySelectorAll('#allPapersBody tr'));
  function apply() {{
    const q = (search.value || '').trim().toLowerCase();
    const k = kind.value;
    const t = theme.value;
    let shown = 0;
    rows.forEach(tr => {{
      const ok = (k === 'all' || tr.dataset.kind === k)
        && (t === 'all' || tr.dataset.theme === t)
        && (!q || (tr.dataset.q || '').includes(q));
      tr.style.display = ok ? '' : 'none';
      if (ok) shown++;
    }});
    count.textContent = '显示 ' + shown + ' / ' + rows.length + ' 篇';
  }}
  if (search) search.addEventListener('input', apply);
  if (kind) kind.addEventListener('change', apply);
  if (theme) theme.addEventListener('change', apply);
}})();
syncProgress();
</script>
</body>
</html>
"""
    return "\n".join(line.rstrip() for line in html_doc.splitlines()) + "\n"


def verify_survey_html(html_text: str, bundle: dict[str, Any], *, docs_dir: Path = DOCS_DIR) -> dict[str, Any]:
    missing_admitted = [
        p["id"] for p in bundle.get("admitted", [])
        if f'data-paper-id="{p["id"]}"' not in html_text and f'href="{p["site_href"]}"' not in html_text
    ]
    missing_site_links = [
        p["id"] for p in bundle.get("admitted", [])
        if f'href="{p["site_href"]}"' not in html_text
    ]
    missing_candidates = [
        c["id"] for c in bundle.get("candidates", [])
        if f'data-paper-id="{c["id"]}"' not in html_text and (not c.get("url") or f'href="{c["url"]}"' not in html_text)
    ]
    routes = sorted(set(SITE_ROUTE_RE.findall(html_text)))
    broken_routes = [r for r in routes if not (docs_dir / f"{r}.md").is_file()]
    clean_html = re.sub(r"<script.*?</script>|<style.*?</style>", "", html_text, flags=re.S)
    raw_bold_matches = MD_BOLD_RE.findall(clean_html)
    unrendered_cites = INLINE_CITE_RE.findall(clean_html)

    main_only = html_text.split('<section class="chapter-section" id="appA">')[0]
    main_only = re.sub(r"<style.*?</style>|<script.*?</script>|<header.*?</header>|<aside.*?</aside>", "", main_only, flags=re.S)
    main_chars = len(re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", main_only)))

    return {
        "ok": not (
            missing_admitted
            or missing_site_links
            or missing_candidates
            or broken_routes
            or raw_bold_matches
            or unrendered_cites
        ),
        "admitted_total": len(bundle.get("admitted", [])),
        "candidates_total": len(bundle.get("candidates", [])),
        "site_links_checked": len(routes),
        "main_prose_chars": main_chars,
        "est_read_minutes": round(main_chars / 430.0, 1),
        "missing_admitted": missing_admitted,
        "missing_site_links": missing_site_links,
        "missing_candidates": missing_candidates,
        "broken_routes": broken_routes,
        "raw_markdown_bold_count": len(raw_bold_matches),
        "unrendered_cite_count": len(unrendered_cites),
    }


def register_survey_in_index(
    *,
    survey_id: str,
    display_name: str,
    filename: str,
    window_start: str,
    window_end: str,
    admitted_count: int,
    candidate_count: int,
    index_path: Path = SURVEYS_INDEX,
) -> dict[str, Any]:
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    if index_path.exists():
        data = json.loads(index_path.read_text(encoding="utf-8"))
    else:
        data = {"version": 1, "updated_at": now_iso, "surveys": []}

    rel_path = f"docs/surveys/{filename}"
    entry = {
        "id": survey_id,
        "name": display_name,
        "filename": filename,
        "original_filename": filename,
        "path": rel_path,
        "url": rel_path,
        "uploaded_at": now_iso,
        "window_start": window_start,
        "window_end": window_end,
        "admitted_count": admitted_count,
        "candidate_count": candidate_count,
    }
    existing = [s for s in data.get("surveys", []) if s.get("id") != survey_id and s.get("filename") != filename]
    data["version"] = 1
    data["updated_at"] = now_iso
    data["surveys"] = [entry, *existing]
    atomic_json(index_path, data)
    return data


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Weekly research survey collector, builder, and verifier.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_col = sub.add_parser("collect", help="Collect & deduplicate 7-day admitted papers and watchlist candidates.")
    p_col.add_argument("--end-day", default=None, help="End date YYYY-MM-DD (default: today Asia/Shanghai)")
    p_col.add_argument("--start-day", default=None, help="Explicit start date YYYY-MM-DD")
    p_col.add_argument("--days", type=int, default=7, help="Window length in days when --start-day is omitted")
    p_col.add_argument("--auto-window", action="store_true", help="Continue seamlessly from previous weekly survey window_end")
    p_col.add_argument("--out", required=True, help="Output bundle JSON path")

    p_bld = sub.add_parser("build", help="Render HTML survey, verify coverage & links, and update docs/surveys/index.json.")
    p_bld.add_argument("--bundle", required=True, help="Input bundle JSON from collect")
    p_bld.add_argument("--content", required=True, help="Synthesized weekly survey content JSON")
    p_bld.add_argument("--out-html", default=None, help="Output HTML path (default: docs/surveys/weekly-survey-START-END.html)")
    p_bld.add_argument("--allow-unassigned", action="store_true", help="Allow papers not explicitly listed in themes")
    p_bld.add_argument("--no-index", action="store_true", help="Skip updating docs/surveys/index.json")

    p_ver = sub.add_parser("verify", help="Verify coverage, in-site links, and markdown hygiene of a survey HTML.")
    p_ver.add_argument("--html", required=True, help="Survey HTML file path")
    p_ver.add_argument("--bundle", required=True, help="Bundle JSON path")

    args = parser.parse_args(argv)

    if args.cmd == "collect":
        bundle = collect_weekly_bundle(
            start_day=args.start_day,
            end_day=args.end_day,
            days=args.days,
            auto_window=args.auto_window,
        )
        out_path = Path(args.out)
        atomic_json(out_path, bundle)
        print(
            f"[WEEKLY_COLLECT] window={bundle['window_start']}..{bundle['window_end']} "
            f"admitted={bundle['admitted_count']} candidates={bundle['candidate_count']} "
            f"total={bundle['total_count']} -> {out_path}"
        )
        return 0

    if args.cmd == "build":
        bundle = json.loads(Path(args.bundle).read_text(encoding="utf-8"))
        content = json.loads(Path(args.content).read_text(encoding="utf-8"))
        html_text = render_weekly_html(bundle, content, allow_unassigned=args.allow_unassigned)
        report = verify_survey_html(html_text, bundle)
        if not report["ok"]:
            print(f"[WEEKLY_VERIFY_FAILED] {json.dumps(report, ensure_ascii=False)}")
            return 2

        s_tok = bundle["window_start"].replace("-", "")
        e_tok = bundle["window_end"].replace("-", "")
        out_html = Path(args.out_html) if args.out_html else (SURVEYS_DIR / f"weekly-survey-{s_tok}-{e_tok}.html")
        out_html.parent.mkdir(parents=True, exist_ok=True)
        out_html.write_text(html_text, encoding="utf-8")

        if not args.no_index:
            survey_id = f"weekly-survey-{s_tok}-{e_tok}"
            short_end = bundle["window_end"][5:]
            display_name = str(
                content.get("index_name")
                or f"{bundle['window_start']}~{short_end} 周度研究全景综述"
            ).strip()
            register_survey_in_index(
                survey_id=survey_id,
                display_name=display_name,
                filename=out_html.name,
                window_start=bundle["window_start"],
                window_end=bundle["window_end"],
                admitted_count=bundle["admitted_count"],
                candidate_count=bundle["candidate_count"],
            )
        print(
            f"[WEEKLY_BUILD_OK] {out_html} | admitted={report['admitted_total']} "
            f"candidates={report['candidates_total']} site_links_verified={report['site_links_checked']} "
            f"prose_chars={report['main_prose_chars']} (~{report['est_read_minutes']} min)"
        )
        return 0

    if args.cmd == "verify":
        bundle = json.loads(Path(args.bundle).read_text(encoding="utf-8"))
        html_text = Path(args.html).read_text(encoding="utf-8")
        report = verify_survey_html(html_text, bundle)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0 if report["ok"] else 2

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
