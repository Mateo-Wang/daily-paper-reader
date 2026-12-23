"""Build structured JSON (`docs/research/map.json`) for the interactive Research Map UI.

Aggregates all curated papers from `docs/_sidebar.md`, per-day `papers.meta.json`,
individual markdown front matter, and `archive/codex_daily/research_map.json` into
the 9 canonical research axes so `#/research/README` renders a visual, filterable,
up-to-date Research Landscape instead of a 1,000-line raw bullet wall.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

ARXIV_RE = re.compile(r"\b(\d{4}\.\d{4,5})(?:v\d+)?\b")
ITEM_RE = re.compile(r'href="([^"]+)"[^>]*data-sidebar-item="([^"]+)"')
DATE_ROUTE_RE = re.compile(r"^#?/(\d{4})(\d{2})/(\d{2})/")

AXES_META: list[dict[str, str]] = [
    {
        "id": "driving",
        "title": "自动驾驶与闭环规划",
        "subtitle": "端到端驾驶、交互决策、轨迹规划、闭环纠偏与安全恢复",
        "color": "#0284c7",
    },
    {
        "id": "robotics",
        "title": "具身智能与机器人控制",
        "subtitle": "VLA、跨本体操作与导航、灵巧手与人形全身控制",
        "color": "#059669",
    },
    {
        "id": "generative_dynamics",
        "title": "世界模型与生成动力学",
        "subtitle": "视频/潜空间世界模型、JEPA、3DGS 仿真与动作条件演化",
        "color": "#6366f1",
    },
    {
        "id": "action_realtime",
        "title": "动作表示与实时系统",
        "subtitle": "扩散/流匹配加速、动作词表、异步执行与端侧低延迟",
        "color": "#d97706",
    },
    {
        "id": "representation_geometry",
        "title": "3D 几何与多模态表征",
        "subtitle": "前馈 3D/4D 重建、视觉几何编码、多传感器对齐与表征隔离",
        "color": "#2563eb",
    },
    {
        "id": "reasoning_causality",
        "title": "慢思考推理与因果对齐",
        "subtitle": "快慢系统切换、思维链接地、反事实因果干预与言行一致",
        "color": "#e11d48",
    },
    {
        "id": "memory_adaptation_agents",
        "title": "长时记忆、TTT 与智能体",
        "subtitle": "流式外部记忆、测试时快权重适应与代码/工具物理脚手架",
        "color": "#7c3aed",
    },
    {
        "id": "rl_data_rewards",
        "title": "强化学习、奖励与数据飞轮",
        "subtitle": "生成策略 RL、偏好对齐、奖励模型、人类视频与失败飞轮",
        "color": "#ea580c",
    },
    {
        "id": "evaluation_science",
        "title": "评测科学与反捷径审计",
        "subtitle": "真实闭环/真机评测、反事实基准、揭示虚高分数与扎实负结果",
        "color": "#0d9488",
    },
]

VALID_AXES = {a["id"] for a in AXES_META}

PAPER_TAG_TO_AXIS: dict[str, str] = {
    "Autonomous Driving": "driving",
    "Embodied Robotics": "robotics",
    "World Models & WAM": "generative_dynamics",
    "Closed-Loop Sim": "generative_dynamics",
    "Action & Real-Time": "action_realtime",
    "3D & Localization": "representation_geometry",
    "VLA & Architecture": "representation_geometry",
    "Reasoning & Causality": "reasoning_causality",
    "Memory & TTT": "memory_adaptation_agents",
    "Agentic Policy": "memory_adaptation_agents",
    "RL & Reward": "rl_data_rewards",
    "Data & Scaling": "rl_data_rewards",
    "Benchmark & Eval": "evaluation_science",
}

README_MOUNT = """<section class="dpr-rmap-page" data-dpr-research-map aria-label="研究脉络地图">
  <div class="dpr-rmap-loading">
    <p>正在加载研究脉络地图…</p>
  </div>
</section>
"""


def _base_id(value: str) -> str:
    m = ARXIV_RE.search(str(value or ""))
    return m.group(1) if m else str(value or "").strip()


def _parse_frontmatter(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    try:
        raw = path.read_text(encoding="utf-8")
        if not raw.startswith("---\n"):
            return {}
        _, fm, _ = raw.split("---", 2)
        parsed = yaml.safe_load(fm)
        return parsed if isinstance(parsed, dict) else {}
    except Exception:
        return {}


def _load_research_map_works(root: Path) -> dict[str, dict[str, Any]]:
    rm_path = root / "archive/codex_daily/research_map.json"
    if not rm_path.exists():
        return {}
    try:
        data = json.loads(rm_path.read_text(encoding="utf-8"))
    except Exception:
        return {}
    by_key: dict[str, dict[str, Any]] = {}
    for w in data.get("works") or []:
        if not isinstance(w, dict):
            continue
        route = str(w.get("route") or "").strip().lstrip("#/")
        pid = _base_id(str(w.get("id") or route))
        if route:
            by_key[route] = w
        if pid:
            by_key.setdefault(pid, w)
    return by_key


def _load_meta_by_route(docs_dir: Path) -> dict[str, dict[str, Any]]:
    by_route: dict[str, dict[str, Any]] = {}
    for p in docs_dir.glob("[0-9][0-9][0-9][0-9][0-9][0-9]/[0-9][0-9]/papers.meta.json"):
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        for item in data.get("papers") or []:
            if not isinstance(item, dict):
                continue
            route = str(item.get("paper_id") or "").strip().lstrip("#/")
            if route:
                by_route[route] = item
    return by_route


def _parse_score(raw_score: Any) -> float | None:
    if raw_score is None or raw_score == "":
        return None
    if isinstance(raw_score, (int, float)):
        return round(float(raw_score), 2)
    m = re.search(r"(\d+(?:\.\d+)?)", str(raw_score))
    return round(float(m.group(1)), 2) if m else None


def _resolve_axes(
    sidebar_tags: list[str],
    rm_work: dict[str, Any] | None,
    fm_meta: dict[str, Any],
) -> list[str]:
    axes: list[str] = []

    def add(ax: str) -> None:
        if ax in VALID_AXES and ax not in axes:
            axes.append(ax)

    # 1. Explicit query:<axis> tags from research_map.json or front matter
    for src_tags in (
        (rm_work or {}).get("tags") or [],
        fm_meta.get("research_axes") or [],
        fm_meta.get("tags") or [],
    ):
        if isinstance(src_tags, str):
            src_tags = [src_tags]
        for t in src_tags:
            s = str(t or "").strip()
            if s.startswith("query:"):
                add(s.removeprefix("query:"))
            elif s.startswith("paper:"):
                mapped = PAPER_TAG_TO_AXIS.get(s.removeprefix("paper:"))
                if mapped:
                    add(mapped)

    # 2. Canonical display tags from sidebar
    for label in sidebar_tags:
        mapped = PAPER_TAG_TO_AXIS.get(label)
        if mapped:
            add(mapped)

    # 3. Fallback if still empty (e.g., general foundation classics)
    if not axes:
        add("representation_geometry")
    return axes


def _metadata_text(value: Any) -> str:
    if isinstance(value, list):
        return ", ".join(filter(None, (_metadata_text(v) for v in value)))
    if isinstance(value, dict):
        return _metadata_text(value.get("name"))
    return " ".join(str(value or "").split())


def build_research_map_data(root: Path) -> dict[str, Any]:
    docs_dir = root / "docs"
    sidebar_path = docs_dir / "_sidebar.md"
    rm_works = _load_research_map_works(root)
    meta_by_route = _load_meta_by_route(docs_dir)

    papers: list[dict[str, Any]] = []
    seen_routes: set[str] = set()

    if sidebar_path.exists():
        for line in sidebar_path.read_text(encoding="utf-8").splitlines():
            m = ITEM_RE.search(line)
            if not m:
                continue
            href = m.group(1).strip()
            route = href.lstrip("#/")
            if not route or route in seen_routes:
                continue
            seen_routes.add(route)
            obj = json.loads(html.unescape(m.group(2)))
            title = str(obj.get("title") or "").strip()
            summary = str(obj.get("evidence") or "").strip()
            raw_tags = obj.get("tags") or []
            display_tags: list[str] = []
            for t in raw_tags:
                if isinstance(t, dict) and t.get("label"):
                    display_tags.append(str(t["label"]).strip())
                elif isinstance(t, str) and t.strip():
                    display_tags.append(t.strip())

            date_match = DATE_ROUTE_RE.match(href)
            date_str = f"{date_match.group(1)}-{date_match.group(2)}-{date_match.group(3)}" if date_match else ""
            pid = _base_id(route)
            rm_work = rm_works.get(route) or rm_works.get(pid)
            meta_item = meta_by_route.get(route) or {}
            md_path = docs_dir / f"{route}.md"
            # A seed paper may still be listed after the site removed its local copy.
            # Its template supplies searchable metadata, never a presumed live route.
            metadata_path = md_path if md_path.is_file() else root / "docs_init" / f"{route}.md"
            fm_meta = _parse_frontmatter(metadata_path)

            score = (
                _parse_score(obj.get("score"))
                or _parse_score(meta_item.get("score"))
                or _parse_score(fm_meta.get("score"))
            )
            pdf_url = str(
                fm_meta.get("pdf")
                or meta_item.get("pdf")
                or (f"https://arxiv.org/pdf/{pid}" if ARXIV_RE.fullmatch(pid) else "")
                or (rm_work or {}).get("source_url")
                or ""
            ).strip()
            mechanism = " ".join(
                str(
                    fm_meta.get("transferable_mechanism")
                    or meta_item.get("transferable_mechanism")
                    or (rm_work or {}).get("transferable_mechanism")
                    or (rm_work or {}).get("mechanism")
                    or ""
                ).split()
            )
            # A paper's own method summary is preferable to internal ranking evidence.
            source = "curated" if mechanism else "tldr"
            if not mechanism:
                mechanism = _metadata_text(fm_meta.get("method") or fm_meta.get("tldr"))
            axes = _resolve_axes(display_tags, rm_work, fm_meta)

            papers.append(
                {
                    "id": pid or route,
                    "route": route,
                    "href": href,
                    "date": date_str,
                    "title": title,
                    "summary": summary,
                    "mechanism": mechanism,
                    "mechanism_source": source if mechanism else "",
                    "title_zh": _metadata_text(fm_meta.get("title_zh")),
                    "authors": _metadata_text(fm_meta.get("authors") or meta_item.get("authors")),
                    "affiliations": _metadata_text(fm_meta.get("affiliations") or meta_item.get("affiliations")),
                    **({"external_only": True} if not md_path.is_file() else {}),
                    "score": score,
                    "tags": display_tags,
                    "axes": axes,
                    "pdf_url": pdf_url,
                }
            )

    # Sort newest first, then highest score
    papers.sort(key=lambda p: (p["date"], p["score"] or 0.0, p["title"]), reverse=True)

    # Compute per-axis summaries & top landmark paper short titles
    axes_payload: list[dict[str, Any]] = []
    for axis in AXES_META:
        aid = axis["id"]
        in_axis = [p for p in papers if aid in p["axes"]]
        ranked = sorted(
            in_axis,
            key=lambda p: (p["score"] or 0.0, p["date"]),
            reverse=True,
        )
        highlights = []
        for p in ranked[:3]:
            short = p["title"].split(":", 1)[0].strip()
            if len(short) > 28:
                short = short[:26].rstrip() + "…"
            highlights.append({"title": short, "href": p["href"], "score": p["score"]})
        axes_payload.append(
            {
                "id": aid,
                "title": axis["title"],
                "subtitle": axis["subtitle"],
                "color": axis["color"],
                "count": len(in_axis),
                "highlights": highlights,
            }
        )

    latest_date = max((p["date"] for p in papers if p["date"]), default="")
    return {
        "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        "latest_date": latest_date,
        "total_papers": len(papers),
        "axes": axes_payload,
        "papers": papers,
    }


def _atomic_write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = ""
    try:
        with tempfile.NamedTemporaryFile(
            "w",
            encoding="utf-8",
            dir=str(path.parent),
            prefix=f".{path.name}.",
            suffix=".tmp",
            delete=False,
        ) as handle:
            tmp = handle.name
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp, path)
    finally:
        if tmp and os.path.exists(tmp):
            os.unlink(tmp)


def write_research_map(root: Path) -> tuple[Path, Path, dict[str, Any]]:
    data = build_research_map_data(root)
    map_path = root / "docs/research/map.json"
    readme_path = root / "docs/research/README.md"
    _atomic_write(map_path, json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    _atomic_write(readme_path, README_MOUNT)
    return map_path, readme_path, data


def main() -> int:
    parser = argparse.ArgumentParser(description="生成交互式「研究脉络地图」数据 docs/research/map.json")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args()
    root = args.root.resolve()
    map_path, readme_path, data = write_research_map(root)
    counts = ", ".join(f"{a['title']}({a['count']})" for a in data["axes"])
    print(
        f"[RESEARCH_MAP] built {data['total_papers']} papers (latest {data['latest_date']}) -> "
        f"{map_path.relative_to(root)} & {readme_path.relative_to(root)}\n  {counts}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
