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
) -> str:
    """Escape text safely, resolve [[Label|id]] or [[id]] citations, and convert **bold** / `code`."""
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
            tip = f"{p['title']} · 评分 {p['score']:.2f}（点击跳转站内精读）"
            return stash(
                f'<a class="paper-cite is-admitted" href="{html.escape(p["site_href"], quote=True)}" '
                f'target="_blank" rel="noopener" data-paper-id="{html.escape(pid, quote=True)}" '
                f'title="{html.escape(tip, quote=True)}">{html.escape(display)}'
                f'<span class="cite-score">{p["score"]:.1f}</span></a>'
            )
        if pid in candidate_map:
            c = candidate_map[pid]
            display = label if "|" in inner else (c.get("title") or pid)
            tip = f"{c['title']}（高质量候选 · 点击查看原文）"
            return stash(
                f'<a class="paper-cite is-candidate" href="{html.escape(c["url"], quote=True)}" '
                f'target="_blank" rel="noopener" data-paper-id="{html.escape(pid, quote=True)}" '
                f'title="{html.escape(tip, quote=True)}">{html.escape(display)}</a>'
            )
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
    page_title = str(content.get("title") or f"{win_start} ~ {win_end} 周度研究全景综述").strip()
    subtitle = str(
        content.get("subtitle")
        or "聚焦自动驾驶、具身智能、世界动作模型与基础方法的周度全景脉络拆解"
    ).strip()

    # Build TOC & thematic sections
    toc_links = [
        '<a href="#overview">一、本周全局研究态势</a>',
        '<a href="#top-picks">二、本周必读 Top 10 导览</a>',
    ]
    theme_blocks: list[str] = []
    for idx, theme in enumerate(themes, 1):
        sec_id = _slug_id(theme.get("id") or f"theme-{idx}", f"theme-{idx}")
        t_title = str(theme.get("title") or f"专题 {idx}").strip()
        t_kicker = str(theme.get("kicker") or f"THEME {idx:02d}").strip()
        toc_links.append(f'<a href="#{sec_id}">{idx}. {html.escape(t_title)}</a>')

        prose_html = "\n".join(
            f"<p>{_render_inline_markup(par, admitted_map, candidate_map)}</p>"
            for par in (theme.get("prose_paragraphs") or [])
            if str(par).strip()
        )

        table_html = ""
        comp = theme.get("comparison_table")
        if isinstance(comp, dict) and comp.get("headers") and comp.get("rows"):
            ths = "".join(f"<th>{html.escape(str(h))}</th>" for h in comp["headers"])
            trs = []
            for row in comp["rows"]:
                tds = "".join(
                    f"<td>{_render_inline_markup(str(cell), admitted_map, candidate_map)}</td>"
                    for cell in row
                )
                trs.append(f"<tr>{tds}</tr>")
            table_html = (
                '<div class="table-wrap"><table class="comp-table">'
                f"<thead><tr>{ths}</tr></thead><tbody>{''.join(trs)}</tbody></table></div>"
            )

        t_admitted = [
            admitted_map[normalize_paper_id(pid) or str(pid).strip()]
            for pid in theme.get("admitted_ids", [])
            if (normalize_paper_id(pid) or str(pid).strip()) in admitted_map
        ]
        admitted_pills = "".join(
            f'<a class="paper-pill" href="{html.escape(p["site_href"], quote=True)}" target="_blank" rel="noopener" '
            f'data-paper-id="{html.escape(p["id"], quote=True)}">'
            f'<span class="pill-score">{p["score"]:.1f}</span>'
            f'<span class="pill-title">{html.escape(p["title"])}</span>'
            f'<span class="pill-arrow">精读 →</span></a>'
            for p in t_admitted
        )
        admitted_strip = (
            f'<div class="theme-admitted"><h4>本专题入库精读直达（{len(t_admitted)} 篇）</h4>'
            f'<div class="pill-grid">{admitted_pills}</div></div>'
            if t_admitted else ""
        )

        t_cands = [
            candidate_map[normalize_paper_id(cid) or str(cid).strip()]
            for cid in theme.get("candidate_ids", [])
            if (normalize_paper_id(cid) or str(cid).strip()) in candidate_map
        ]
        cand_items = "".join(
            f'<li data-paper-id="{html.escape(c["id"], quote=True)}">'
            f'<div class="cand-row-top">'
            f'<a class="cand-link" href="{html.escape(c["url"], quote=True)}" target="_blank" rel="noopener">'
            f'{html.escape(c["title"])}</a>'
            f'<span class="cand-meta">{html.escape(c["id"])} · {html.escape(c["date"])} · {html.escape(c["tag"])}</span>'
            f'</div>'
            f'<p class="cand-summary">{html.escape(c["summary"])}</p></li>'
            for c in t_cands
        )
        cand_radar = (
            f'<details class="cand-radar"><summary>本专题延伸候选雷达（{len(t_cands)} 篇，点击展开）</summary>'
            f'<div class="cand-radar-head"><span>以下为未进入每日精读配额但值得了解的高质量候选</span>'
            f'<a href="../../#/candidates/README" target="_blank" rel="noopener">打开站内高质量候选库 →</a></div>'
            f'<ul class="cand-list">{cand_items}</ul></details>'
            if t_cands else ""
        )

        theme_blocks.append(
            f'<section class="survey-section" id="{sec_id}">'
            f'<p class="section-kicker">{html.escape(t_kicker)}</p>'
            f'<h2>{idx}. {html.escape(t_title)}</h2>'
            f'{prose_html}{table_html}{admitted_strip}{cand_radar}</section>'
        )

    toc_links.append('<a href="#takeaways">四、跨篇方法启发与下周观察点</a>')
    toc_links.append('<a href="#all-papers">五、本周全量论文可检索总表</a>')

    overview_html = "\n".join(
        f"<p>{_render_inline_markup(par, admitted_map, candidate_map)}</p>"
        for par in (content.get("overview_paragraphs") or [])
        if str(par).strip()
    )

    top_cards: list[str] = []
    for rank, pick in enumerate(content.get("top_picks") or [], 1):
        pid = normalize_paper_id(pick.get("id")) or str(pick.get("id") or "").strip()
        p = admitted_map.get(pid)
        if not p:
            continue
        tags_html = "".join(f'<span class="tag-chip">{html.escape(t)}</span>' for t in p.get("display_tags", []))
        headline = _render_inline_markup(str(pick.get("headline") or p.get("sidebar_summary") or ""), admitted_map, candidate_map)
        why = _render_inline_markup(str(pick.get("why_read") or ""), admitted_map, candidate_map)
        top_cards.append(
            f'<article class="top-card" data-paper-id="{html.escape(pid, quote=True)}">'
            f'<div class="top-card-head"><span class="top-rank">#{rank:02d}</span>'
            f'<span class="top-score">{p["score"]:.2f}</span>'
            f'<span class="top-date">{html.escape(p["date"])}</span></div>'
            f'<h3><a href="{html.escape(p["site_href"], quote=True)}" target="_blank" rel="noopener">{html.escape(p["title"])}</a></h3>'
            f'<p class="top-headline">{headline}</p>'
            f'<p class="top-why">{why}</p>'
            f'<div class="top-card-foot"><div class="tag-row">{tags_html}</div>'
            f'<div class="btn-row">'
            f'<a class="btn-primary" href="{html.escape(p["site_href"], quote=True)}" target="_blank" rel="noopener">站内精读 →</a>'
            f'<a class="btn-ghost" href="{html.escape(p["pdf_url"], quote=True)}" target="_blank" rel="noopener">原文 PDF</a>'
            f'</div></div></article>'
        )

    takeaways_html = "".join(
        f"<li>{_render_inline_markup(str(item), admitted_map, candidate_map)}</li>"
        for item in (content.get("takeaways") or [])
        if str(item).strip()
    )

    # Full searchable paper table rows (all admitted + all candidates)
    all_rows: list[str] = []
    all_tracks: set[str] = set()
    for p in admitted:
        track = p["display_tags"][0] if p.get("display_tags") else "General / Foundation"
        all_tracks.add(track)
        tier_label = "优先精读" if p.get("intake_tier") == "priority_reading" else "入库精读"
        all_rows.append(
            f'<tr data-kind="admitted" data-track="{html.escape(track, quote=True)}" data-paper-id="{html.escape(p["id"], quote=True)}">'
            f'<td><span class="badge is-admitted">{tier_label}</span></td>'
            f'<td class="mono">{html.escape(p["id"])}</td>'
            f'<td><a class="row-title" href="{html.escape(p["site_href"], quote=True)}" target="_blank" rel="noopener">{html.escape(p["title"])}</a>'
            f'<div class="row-sub">{html.escape(p.get("sidebar_summary") or p.get("tldr") or "")}</div></td>'
            f'<td>{html.escape(track)}</td>'
            f'<td class="mono">{p["score"]:.2f}</td>'
            f'<td class="mono">{html.escape(p["date"])}</td>'
            f'<td class="row-actions"><a href="{html.escape(p["site_href"], quote=True)}" target="_blank" rel="noopener">站内精读</a> · '
            f'<a href="{html.escape(p["pdf_url"], quote=True)}" target="_blank" rel="noopener">PDF</a></td></tr>'
        )
    for c in candidates:
        track = c.get("tag") or "General / Foundation"
        all_tracks.add(track)
        all_rows.append(
            f'<tr data-kind="candidate" data-track="{html.escape(track, quote=True)}" data-paper-id="{html.escape(c["id"], quote=True)}">'
            f'<td><span class="badge is-candidate">高质量候选</span></td>'
            f'<td class="mono">{html.escape(c["id"])}</td>'
            f'<td><a class="row-title" href="{html.escape(c["url"], quote=True)}" target="_blank" rel="noopener">{html.escape(c["title"])}</a>'
            f'<div class="row-sub">{html.escape(c["summary"])}</div></td>'
            f'<td>{html.escape(track)}</td>'
            f'<td class="mono">—</td>'
            f'<td class="mono">{html.escape(c["date"])}</td>'
            f'<td class="row-actions"><a href="{html.escape(c["url"], quote=True)}" target="_blank" rel="noopener">原文链接</a></td></tr>'
        )

    track_options = "".join(
        f'<option value="{html.escape(t, quote=True)}">{html.escape(t)}</option>'
        for t in sorted(all_tracks)
    )

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(page_title)} · Daily Paper Reader</title>
  <script>
    (function(){{
      try {{
        var saved = localStorage.getItem('dpr.theme.v1');
        var dark = saved === 'dark' || (!saved && matchMedia('(prefers-color-scheme: dark)').matches);
        if (dark) document.documentElement.classList.add('dark');
      }} catch(_) {{}}
    }})();
  </script>
  <style>
    :root {{
      --bg: #fcfbf8; --surface: #ffffff; --surface-2: #f4f2ec; --border: #e6e2d8;
      --text: #1c1b18; --muted: #66625a; --accent: #1d4ed8; --accent-soft: #eff6ff;
      --green: #15803d; --green-soft: #f0fdf4; --amber: #b45309; --amber-soft: #fffbeb;
      --shadow: 0 2px 12px rgba(0,0,0,.04);
    }}
    html.dark {{
      --bg: #161618; --surface: #1f1f23; --surface-2: #28282d; --border: #34343b;
      --text: #f2f1ed; --muted: #a1a09a; --accent: #60a5fa; --accent-soft: rgba(96,165,250,.14);
      --green: #4ade80; --green-soft: rgba(74,222,128,.12); --amber: #fbbf24; --amber-soft: rgba(251,191,36,.12);
      --shadow: 0 2px 14px rgba(0,0,0,.28);
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0; background: var(--bg); color: var(--text);
      font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "PingFang SC", "Hiragino Sans GB", sans-serif;
      line-height: 1.75; font-size: 15.5px;
    }}
    a {{ color: var(--accent); text-decoration: none; }}
    a:hover {{ text-decoration: underline; }}
    .topbar {{
      position: sticky; top: 0; z-index: 40; backdrop-filter: blur(12px);
      background: color-mix(in srgb, var(--bg) 88%, transparent);
      border-bottom: 1px solid var(--border); padding: 10px 24px;
      display: flex; align-items: center; justify-content: space-between; gap: 16px; flex-wrap: wrap;
    }}
    .topbar-nav {{ display: flex; gap: 16px; align-items: center; flex-wrap: wrap; font-size: 13.5px; font-weight: 500; }}
    .topbar-nav a {{ color: var(--muted); }}
    .topbar-nav a:hover {{ color: var(--text); text-decoration: none; }}
    .topbar-brand {{ font-weight: 700; color: var(--text) !important; }}
    .theme-btn {{
      border: 1px solid var(--border); background: var(--surface); color: var(--text);
      border-radius: 999px; padding: 5px 12px; font-size: 12.5px; cursor: pointer;
    }}
    .layout {{
      max-width: 1280px; margin: 0 auto; padding: 28px 24px 72px;
      display: grid; grid-template-columns: 240px minmax(0, 1fr); gap: 36px; align-items: start;
    }}
    @media (max-width: 960px) {{
      .layout {{ grid-template-columns: 1fr; }}
      .toc {{ position: static !important; max-height: none !important; }}
    }}
    .toc {{
      position: sticky; top: 68px; max-height: calc(100vh - 92px); overflow-y: auto;
      background: var(--surface); border: 1px solid var(--border); border-radius: 14px; padding: 16px;
      box-shadow: var(--shadow);
    }}
    .toc-title {{ font-size: 12px; font-weight: 700; letter-spacing: .06em; color: var(--muted); margin: 0 0 10px; text-transform: uppercase; }}
    .toc a {{ display: block; padding: 5px 8px; border-radius: 8px; font-size: 13px; color: var(--muted); line-height: 1.4; }}
    .toc a:hover {{ background: var(--surface-2); color: var(--text); text-decoration: none; }}
    .hero {{
      background: var(--surface); border: 1px solid var(--border); border-radius: 18px;
      padding: 28px 30px; margin-bottom: 28px; box-shadow: var(--shadow);
    }}
    .hero-eyebrow {{ font-size: 12px; letter-spacing: .08em; text-transform: uppercase; color: var(--accent); font-weight: 700; margin: 0 0 8px; }}
    .hero h1 {{ margin: 0 0 10px; font-size: 28px; line-height: 1.28; letter-spacing: -.02em; }}
    .hero-sub {{ margin: 0 0 18px; color: var(--muted); font-size: 15px; }}
    .stats-bar {{ display: flex; gap: 12px; flex-wrap: wrap; }}
    .stat-pill {{
      background: var(--surface-2); border: 1px solid var(--border); border-radius: 10px;
      padding: 8px 14px; font-size: 13px; color: var(--muted);
    }}
    .stat-pill strong {{ color: var(--text); font-size: 15px; margin-right: 4px; }}
    .survey-section {{
      background: var(--surface); border: 1px solid var(--border); border-radius: 16px;
      padding: 26px 28px; margin-bottom: 24px; box-shadow: var(--shadow);
    }}
    .section-kicker {{ font-size: 11.5px; letter-spacing: .08em; text-transform: uppercase; color: var(--accent); font-weight: 700; margin: 0 0 4px; }}
    .survey-section h2 {{ margin: 0 0 16px; font-size: 21px; line-height: 1.35; }}
    .survey-section p {{ margin: 0 0 14px; }}
    .paper-cite {{
      display: inline-flex; align-items: baseline; gap: 4px; padding: 0 6px; border-radius: 6px;
      font-weight: 600; text-decoration: none !important; transition: opacity .15s;
    }}
    .paper-cite.is-admitted {{ background: var(--accent-soft); color: var(--accent); }}
    .paper-cite.is-candidate {{ background: var(--amber-soft); color: var(--amber); }}
    .paper-cite:hover {{ opacity: .82; }}
    .cite-score {{ font-size: 11px; opacity: .8; font-weight: 700; }}
    .top-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 14px; }}
    .top-card {{
      border: 1px solid var(--border); background: var(--surface-2); border-radius: 12px;
      padding: 16px; display: flex; flex-direction: column; gap: 8px;
    }}
    .top-card-head {{ display: flex; align-items: center; gap: 8px; font-size: 12px; color: var(--muted); }}
    .top-rank {{ font-weight: 800; color: var(--accent); }}
    .top-score {{ background: var(--green-soft); color: var(--green); padding: 1px 7px; border-radius: 999px; font-weight: 700; }}
    .top-card h3 {{ margin: 0; font-size: 15px; line-height: 1.4; }}
    .top-card h3 a {{ color: var(--text); }}
    .top-headline {{ margin: 0 !important; font-size: 13.8px; font-weight: 500; }}
    .top-why {{ margin: 0 !important; font-size: 13px; color: var(--muted); flex: 1; }}
    .top-card-foot {{ display: flex; justify-content: space-between; align-items: center; gap: 8px; flex-wrap: wrap; margin-top: 4px; }}
    .tag-row {{ display: flex; gap: 6px; flex-wrap: wrap; }}
    .tag-chip {{ font-size: 11px; padding: 2px 7px; border-radius: 6px; background: var(--surface); border: 1px solid var(--border); color: var(--muted); }}
    .btn-row {{ display: flex; gap: 8px; }}
    .btn-primary, .btn-ghost {{ font-size: 12px; padding: 4px 10px; border-radius: 7px; font-weight: 600; text-decoration: none !important; }}
    .btn-primary {{ background: var(--accent); color: #fff; }}
    .btn-ghost {{ background: var(--surface); border: 1px solid var(--border); color: var(--text); }}
    .table-wrap {{ overflow-x: auto; margin: 16px 0; }}
    .comp-table, .all-table {{ width: 100%; border-collapse: collapse; font-size: 13.5px; }}
    .comp-table th, .comp-table td, .all-table th, .all-table td {{
      border-bottom: 1px solid var(--border); padding: 10px 10px; text-align: left; vertical-align: top;
    }}
    .comp-table th, .all-table th {{ background: var(--surface-2); font-size: 12.5px; color: var(--muted); font-weight: 700; }}
    .theme-admitted {{ margin-top: 18px; padding-top: 14px; border-top: 1px dashed var(--border); }}
    .theme-admitted h4 {{ margin: 0 0 10px; font-size: 13.5px; color: var(--muted); }}
    .pill-grid {{ display: flex; flex-direction: column; gap: 8px; }}
    .paper-pill {{
      display: grid; grid-template-columns: 44px minmax(0, 1fr) auto; gap: 10px; align-items: center;
      padding: 8px 12px; border-radius: 10px; background: var(--surface-2); border: 1px solid var(--border);
      color: var(--text); font-size: 13.5px; text-decoration: none !important;
    }}
    .paper-pill:hover {{ border-color: var(--accent); }}
    .pill-score {{ font-weight: 700; color: var(--green); text-align: center; background: var(--green-soft); border-radius: 6px; padding: 2px 0; font-size: 12px; }}
    .pill-title {{ font-weight: 500; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }}
    .pill-arrow {{ font-size: 12px; color: var(--accent); font-weight: 600; }}
    .cand-radar {{ margin-top: 14px; border: 1px solid var(--border); border-radius: 10px; padding: 10px 14px; background: var(--surface-2); }}
    .cand-radar summary {{ cursor: pointer; font-size: 13.5px; font-weight: 600; color: var(--text); }}
    .cand-radar-head {{ display: flex; justify-content: space-between; align-items: center; gap: 10px; flex-wrap: wrap; margin: 10px 0; font-size: 12.5px; color: var(--muted); }}
    .cand-list {{ list-style: none; padding: 0; margin: 0; display: flex; flex-direction: column; gap: 10px; }}
    .cand-list li {{ padding: 8px 10px; border-radius: 8px; background: var(--surface); border: 1px solid var(--border); }}
    .cand-row-top {{ display: flex; justify-content: space-between; gap: 10px; flex-wrap: wrap; align-items: baseline; }}
    .cand-link {{ font-weight: 600; font-size: 13.5px; }}
    .cand-meta {{ font-size: 11.5px; color: var(--muted); font-family: ui-monospace, SFMono-Regular, monospace; }}
    .cand-summary {{ margin: 4px 0 0 !important; font-size: 13px; color: var(--muted); }}
    .takeaways-list {{ padding-left: 20px; margin: 0; display: flex; flex-direction: column; gap: 10px; }}
    .filter-bar {{ display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 14px; align-items: center; }}
    .filter-bar input, .filter-bar select {{
      background: var(--surface-2); color: var(--text); border: 1px solid var(--border);
      border-radius: 8px; padding: 7px 11px; font-size: 13.5px;
    }}
    .filter-bar input {{ flex: 1; min-width: 220px; }}
    .filter-count {{ font-size: 12.5px; color: var(--muted); }}
    .badge {{ display: inline-block; font-size: 11.5px; font-weight: 700; padding: 2px 8px; border-radius: 999px; white-space: nowrap; }}
    .badge.is-admitted {{ background: var(--accent-soft); color: var(--accent); }}
    .badge.is-candidate {{ background: var(--amber-soft); color: var(--amber); }}
    .row-title {{ font-weight: 600; color: var(--text); }}
    .row-sub {{ font-size: 12.5px; color: var(--muted); margin-top: 2px; }}
    .row-actions {{ white-space: nowrap; font-size: 12.5px; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, monospace; font-size: 12.5px; white-space: nowrap; }}
    code {{ background: var(--surface-2); padding: 1px 5px; border-radius: 5px; font-size: 13px; }}
  </style>
</head>
<body>
  <header class="topbar">
    <nav class="topbar-nav" aria-label="站内导航">
      <a class="topbar-brand" href="../../#/">Daily Paper Reader</a>
      <a href="../../#/">首页</a>
      <a href="../../#/research/README">研究脉络地图</a>
      <a href="../../#/candidates/README">高质量候选库</a>
      <a href="../../#/tutorial/README">文献综述阅读区</a>
    </nav>
    <button type="button" class="theme-btn" id="themeToggle">切换深浅色</button>
  </header>

  <div class="layout">
    <aside class="toc" aria-label="目录">
      <p class="toc-title">周度综述目录</p>
      {''.join(toc_links)}
    </aside>

    <main>
      <section class="hero">
        <p class="hero-eyebrow">WEEKLY RESEARCH SYNTHESIS · {html.escape(win_start)} ~ {html.escape(win_end)}</p>
        <h1>{html.escape(page_title)}</h1>
        <p class="hero-sub">{html.escape(subtitle)}</p>
        <div class="stats-bar">
          <div class="stat-pill"><strong>{bundle['total_count']}</strong>本周覆盖总计</div>
          <div class="stat-pill"><strong>{bundle['admitted_count']}</strong>入库精读（均可直达站内笔记）</div>
          <div class="stat-pill"><strong>{bundle['candidate_count']}</strong>高质量候选（全量归档）</div>
          <div class="stat-pill"><strong>{len(themes)}</strong>核心研究专题</div>
        </div>
      </section>

      <section class="survey-section" id="overview">
        <p class="section-kicker">GLOBAL LANDSCAPE</p>
        <h2>一、本周全局研究态势</h2>
        {overview_html}
      </section>

      <section class="survey-section" id="top-picks">
        <p class="section-kicker">ESSENTIAL READING</p>
        <h2>二、本周必读 Top 10 导览</h2>
        <div class="top-grid">{''.join(top_cards)}</div>
      </section>

      {''.join(theme_blocks)}

      <section class="survey-section" id="takeaways">
        <p class="section-kicker">ENGINEERING INSIGHTS</p>
        <h2>四、跨篇方法启发与下周观察点</h2>
        <ol class="takeaways-list">{takeaways_html}</ol>
      </section>

      <section class="survey-section" id="all-papers">
        <p class="section-kicker">COMPLETE INDEX · ZERO OMISSION</p>
        <h2>五、本周全量论文可检索总表</h2>
        <div class="filter-bar">
          <input type="search" id="paperSearch" placeholder="按论文标题、arXiv ID、中文概括检索…" />
          <select id="kindFilter">
            <option value="all">全部类型（{bundle['total_count']}）</option>
            <option value="admitted">仅看入库精读（{bundle['admitted_count']}）</option>
            <option value="candidate">仅看高质量候选（{bundle['candidate_count']}）</option>
          </select>
          <select id="trackFilter">
            <option value="all">全部赛道</option>
            {track_options}
          </select>
          <span class="filter-count" id="filterCount">显示 {bundle['total_count']} 篇</span>
        </div>
        <div class="table-wrap">
          <table class="all-table" id="allPapersTable">
            <thead>
              <tr><th>类型</th><th>ID</th><th>论文与核心概括</th><th>赛道</th><th>评分</th><th>日期</th><th>入口</th></tr>
            </thead>
            <tbody>{''.join(all_rows)}</tbody>
          </table>
        </div>
      </section>
    </main>
  </div>

  <script>
    (function(){{
      var btn = document.getElementById('themeToggle');
      if (btn) btn.addEventListener('click', function(){{
        var dark = document.documentElement.classList.toggle('dark');
        try {{ localStorage.setItem('dpr.theme.v1', dark ? 'dark' : 'light'); }} catch(_) {{}}
      }});
      var search = document.getElementById('paperSearch');
      var kind = document.getElementById('kindFilter');
      var track = document.getElementById('trackFilter');
      var countEl = document.getElementById('filterCount');
      var rows = Array.prototype.slice.call(document.querySelectorAll('#allPapersTable tbody tr'));
      function applyFilter(){{
        var q = (search.value || '').trim().toLowerCase();
        var k = kind.value;
        var t = track.value;
        var visible = 0;
        rows.forEach(function(tr){{
          var okKind = k === 'all' || tr.getAttribute('data-kind') === k;
          var okTrack = t === 'all' || tr.getAttribute('data-track') === t;
          var okQ = !q || tr.textContent.toLowerCase().indexOf(q) !== -1;
          var show = okKind && okTrack && okQ;
          tr.style.display = show ? '' : 'none';
          if (show) visible += 1;
        }});
        countEl.textContent = '显示 ' + visible + ' / ' + rows.length + ' 篇';
      }}
      [search, kind, track].forEach(function(el){{ el.addEventListener('input', applyFilter); el.addEventListener('change', applyFilter); }});
    }})();
  </script>
</body>
</html>
"""


def verify_survey_html(html_text: str, bundle: dict[str, Any], *, docs_dir: Path = DOCS_DIR) -> dict[str, Any]:
    missing_admitted = [
        p["id"] for p in bundle.get("admitted", [])
        if f'data-paper-id="{p["id"]}"' not in html_text
    ]
    missing_candidates = [
        c["id"] for c in bundle.get("candidates", [])
        if f'data-paper-id="{c["id"]}"' not in html_text
    ]
    routes = sorted(set(SITE_ROUTE_RE.findall(html_text)))
    broken_routes = [r for r in routes if not (docs_dir / f"{r}.md").is_file()]
    raw_bold_matches = MD_BOLD_RE.findall(re.sub(r"<script.*?</script>|<style.*?</style>", "", html_text, flags=re.S))

    return {
        "ok": not (missing_admitted or missing_candidates or broken_routes or raw_bold_matches),
        "admitted_total": len(bundle.get("admitted", [])),
        "candidates_total": len(bundle.get("candidates", [])),
        "site_links_checked": len(routes),
        "missing_admitted": missing_admitted,
        "missing_candidates": missing_candidates,
        "broken_routes": broken_routes,
        "raw_markdown_bold_count": len(raw_bold_matches),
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
            f"candidates={report['candidates_total']} site_links_verified={report['site_links_checked']}"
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
