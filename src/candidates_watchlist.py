"""High-quality candidates watchlist manager (首页独立「高质量候选」板块).

Stores un-ingested high-value papers discovered each day (title + concise plain-Chinese
one-line summary + original PDF/paper URL + optional domain tag) grouped by date in
`docs/candidates/index.json`, completely isolated from `docs/_sidebar.md` so it never
clutters the main curated reading list.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

WATCHLIST_JSON_REL = Path("docs/candidates/index.json")
WATCHLIST_README_REL = Path("docs/candidates/README.md")

ARXIV_ID_RE = re.compile(r"\b(\d{4}\.\d{4,5})(?:v\d+)?\b")

README_TEMPLATE = """<section class="dpr-candidates-page" data-dpr-candidates-page aria-label="高质量候选论文库">
  <div class="dpr-candidates-loading">
    <p>正在加载高质量候选论文列表…</p>
  </div>
</section>
"""


def format_day(raw_day: str) -> str:
    token = str(raw_day or "").strip()
    if re.fullmatch(r"\d{8}", token):
        return f"{token[:4]}-{token[4:6]}-{token[6:8]}"
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", token):
        return token
    raise ValueError(f"无效日期格式（应为 YYYYMMDD 或 YYYY-MM-DD）：{raw_day}")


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
    clean_url = str(url or "").strip()
    if clean_url:
        return "web-" + hashlib.sha256(clean_url.encode("utf-8")).hexdigest()[:12]
    return ""


def normalize_url(url: Any, paper_id: str) -> str:
    clean = str(url or "").strip()
    if clean:
        return clean
    if ARXIV_ID_RE.fullmatch(paper_id):
        return f"https://arxiv.org/pdf/{paper_id}"
    return ""


def collect_admitted_ids(docs_dir: Path) -> set[str]:
    """Collect base arXiv IDs / web IDs already present in docs/_sidebar.md or daily notes."""
    admitted: set[str] = set()
    sidebar = docs_dir / "_sidebar.md"
    if sidebar.exists():
        text = sidebar.read_text(encoding="utf-8", errors="ignore")
        admitted.update(ARXIV_ID_RE.findall(text))
        admitted.update(re.findall(r"web-[a-f0-9]{12,16}", text))
    if docs_dir.exists():
        for path in docs_dir.glob("[0-9][0-9][0-9][0-9][0-9][0-9]/[0-9][0-9]/*.md"):
            name = path.name
            match = ARXIV_ID_RE.search(name)
            if match:
                admitted.add(match.group(1))
            web = re.match(r"(web-[a-f0-9]{12,16})-", name)
            if web:
                admitted.add(web.group(1))
    return admitted


def _normalize_item(raw: dict[str, Any]) -> dict[str, Any] | None:
    if not isinstance(raw, dict):
        return None
    title = " ".join(str(raw.get("title") or "").split())
    summary = " ".join(str(raw.get("summary") or raw.get("summary_zh") or raw.get("tldr") or "").split())
    pid = normalize_paper_id(raw.get("id") or raw.get("paper_id"), raw.get("url") or raw.get("pdf_url"))
    url = normalize_url(raw.get("url") or raw.get("pdf_url"), pid)
    if not title or not url:
        return None
    tag = " ".join(str(raw.get("tag") or raw.get("domain") or "").split())
    source = " ".join(str(raw.get("source") or ("arxiv" if ARXIV_ID_RE.fullmatch(pid) else "web")).split())
    item: dict[str, Any] = {
        "id": pid,
        "title": title,
        "summary": summary,
        "url": url,
    }
    for field in ("authors", "affiliations"):
        value = raw.get(field)
        if isinstance(value, list):
            value = ", ".join(v.strip() for v in value if isinstance(v, str) and v.strip())
        if isinstance(value, str) and value.strip():
            item[field] = value.strip()
    if tag:
        item["tag"] = tag
    if source:
        item["source"] = source
    return item


def load_watchlist(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"updated_at": "", "total_count": 0, "day_count": 0, "days": []}
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        return {"updated_at": "", "total_count": 0, "day_count": 0, "days": []}
    return data


def merge_watchlist(
    existing: dict[str, Any] | None,
    day_items_map: dict[str, Iterable[dict[str, Any]]],
    *,
    admitted_ids: set[str] | None = None,
    updated_at: str | None = None,
) -> dict[str, Any]:
    """Merge one or more dates of high-quality candidates without any daily cap."""
    admitted = set(admitted_ids or ())
    days_by_date: dict[str, list[dict[str, Any]]] = {}

    for group in (existing or {}).get("days") or []:
        if not isinstance(group, dict):
            continue
        try:
            date_key = format_day(str(group.get("date") or ""))
        except ValueError:
            continue
        bucket = days_by_date.setdefault(date_key, [])
        for raw in group.get("items") or []:
            item = _normalize_item(raw)
            if item and item["id"] not in admitted:
                bucket.append(item)

    for raw_day, raw_items in day_items_map.items():
        date_key = format_day(raw_day)
        bucket = days_by_date.setdefault(date_key, [])
        by_id = {it["id"]: idx for idx, it in enumerate(bucket)}
        for raw in raw_items:
            item = _normalize_item(raw)
            if not item or item["id"] in admitted:
                continue
            if item["id"] in by_id:
                existing_item = bucket[by_id[item["id"]]]
                if not item["summary"] and existing_item.get("summary"):
                    item["summary"] = existing_item["summary"]
                if not item.get("tag") and existing_item.get("tag"):
                    item["tag"] = existing_item["tag"]
                bucket[by_id[item["id"]]] = item
            else:
                by_id[item["id"]] = len(bucket)
                bucket.append(item)

    # Deduplicate across dates: newest date wins if the same paper appeared on multiple days
    seen_global: set[str] = set()
    final_days: list[dict[str, Any]] = []
    total_count = 0
    for date_key in sorted(days_by_date.keys(), reverse=True):
        clean_items: list[dict[str, Any]] = []
        for item in days_by_date[date_key]:
            key = item["id"] or item["url"]
            if key in seen_global or item["id"] in admitted:
                continue
            seen_global.add(key)
            clean_items.append(item)
        if clean_items:
            final_days.append({"date": date_key, "items": clean_items})
            total_count += len(clean_items)

    ts = updated_at or datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    return {
        "updated_at": ts,
        "total_count": total_count,
        "day_count": len(final_days),
        "days": final_days,
    }


def _atomic_write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_name = ""
    try:
        with tempfile.NamedTemporaryFile(
            "w",
            encoding="utf-8",
            dir=str(path.parent),
            prefix=f".{path.name}.",
            suffix=".tmp",
            delete=False,
        ) as handle:
            tmp_name = handle.name
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, path)
    finally:
        if tmp_name and os.path.exists(tmp_name):
            os.unlink(tmp_name)


def save_watchlist(root: Path, data: dict[str, Any]) -> tuple[Path, Path]:
    json_path = root / WATCHLIST_JSON_REL
    readme_path = root / WATCHLIST_README_REL
    _atomic_write_text(json_path, json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    if not readme_path.exists():
        _atomic_write_text(readme_path, README_TEMPLATE)
    return json_path, readme_path


def main() -> int:
    parser = argparse.ArgumentParser(description="更新首页「高质量候选」论文库（docs/candidates/index.json）")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--day", default="", help="单日日期（YYYYMMDD 或 YYYY-MM-DD），当 --input 为列表时必填")
    parser.add_argument("--input", type=Path, required=True, help="输入 JSON（单日列表或 {date: [items]} 字典）")
    parser.add_argument("--no-admitted-filter", action="store_true", help="跳过与 docs/_sidebar.md 已精读论文的去重")
    args = parser.parse_args()

    root = args.root.resolve()
    raw = json.loads(args.input.read_text(encoding="utf-8"))
    if isinstance(raw, list):
        if not args.day:
            parser.error("输入为列表时必须指定 --day")
        day_map = {args.day: raw}
    elif isinstance(raw, dict):
        day_map = raw
    else:
        parser.error("输入 JSON 必须是数组或按日期映射的字典")

    existing = load_watchlist(root / WATCHLIST_JSON_REL)
    admitted = set() if args.no_admitted_filter else collect_admitted_ids(root / "docs")
    merged = merge_watchlist(existing, day_map, admitted_ids=admitted)
    json_path, readme_path = save_watchlist(root, merged)
    print(
        f"[CANDIDATES] saved {merged['total_count']} items across {merged['day_count']} days -> "
        f"{json_path.relative_to(root)} & {readme_path.relative_to(root)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
