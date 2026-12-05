"""每日候选初筛：可复现的相关度排序，替代每次临时手写的关键词脚本。

设计要点（对应 2026-12 的审计结论）：
- 只衡量“与研究轴的相关度”，不衡量质量；质量由全文阅读后的三维打分决定。
- 不按 arXiv 分类加分（旧脚本 cs.RO +2 / cs.CV +1 让机器人系统性压过驾驶）。
- 驾驶轴区分强词与弱词：lane / traffic / radar / BEV 等弱词只有与强词同现才计分，
  避免把泛交通、泛雷达论文当成驾驶论文。
- 中心领域（驾驶、机器人）按画像权重加权，并在候选清单中为驾驶保留最低占比。
- HF 热榜、Awesome 清单只是发现信号，加分很小，不能把热度当质量。
- 超出时间窗口的旧作标记为 backfill，并限制其在候选清单中的数量。

用法：
    python src/daily_triage.py --candidates arxiv_unseen.json --out shortlist.json \
        [--hf hf_daily.json] [--awesome awesome_ids.json] [--day 20261205]
"""
from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROFILE_PATH = ROOT / "scripts" / "codex_research_profile.json"

# 每条轴：strong 命中即计分；weak 只在同轴 strong 已命中时追加计分。
DEFAULT_AXIS_PATTERNS: dict[str, dict[str, list[str]]] = {
    "driving": {
        "strong": [
            "autonomous driving", "self-driving", "end-to-end driving", "driving policy", "driving policies",
            "driving scene", "driving scenes", "driving world model", "driving vla", "ego vehicle", "ego-vehicle",
            "autonomous vehicle", "autonomous vehicles", "nuscenes", "navsim", "nuplan", "carla", "waymo",
            "bench2drive", "argoverse", "kitti", "motion forecasting", "trajectory prediction",
            "motion planning for driving", "v2x", "vehicle-to-everything", "planning for autonomous",
            "drivelm", "openscene", "highway driving", "urban driving", "autonomous-driving",
            # “driving + 名词”泛指驾驶任务；排除 driving force/factor 等非驾驶用法
            r"re:driving[ -](?!forces?\b|factors?\b|mechanisms?\b|signals?\b)[a-z]+",
        ],
        "weak": [
            "lane", "traffic", "radar", "lidar", "bev", "bird's-eye", "occupancy", "trajectory planning",
            "closed-loop", "pdms", "epdms", "collision", "pedestrian", "intersection",
        ],
    },
    "robotics": {
        "strong": [
            "robot", "robots", "robotic", "manipulation", "humanoid", "quadruped", "dexterous", "grasping",
            "bimanual", "vision-language-action", "vla", "embodied", "teleoperation", "sim-to-real",
            "loco-manipulation", "mobile manipulator", "visuomotor",
        ],
        "weak": ["tactile", "locomotion", "navigation", "gripper", "end-effector", "policy learning"],
    },
    "representation_geometry": {
        "strong": [
            "3d reconstruction", "4d reconstruction", "gaussian splatting", "3dgs", "scene flow", "point tracking",
            "depth estimation", "slam", "spatial intelligence", "self-supervised", "point cloud",
            "feed-forward reconstruction", "vggt", "dinov", "representation learning",
        ],
        "weak": ["multi-view", "multiview", "pose estimation", "odometry", "occupancy", "geometry"],
    },
    "generative_dynamics": {
        "strong": [
            "world model", "world models", "world-action", "world action model", "world action models", "jepa", "video generation",
            "video diffusion", "action-conditioned", "latent dynamics", "generative simulation",
            "interactive world", "video world model",
        ],
        "weak": ["dynamics model", "future prediction", "diffusion", "simulator"],
    },
    "action_realtime": {
        "strong": [
            "flow matching", "meanflow", "consistency model", "action chunking", "diffusion policy",
            "action tokenizer", "action tokenization", "one-step generation", "real-time control",
            "asynchronous execution", "control barrier", "whole-body control", "inference latency",
        ],
        "weak": ["real-time", "latency", "distillation", "mpc", "quantization", "speculative decoding"],
    },
    "reasoning_causality": {
        "strong": [
            "chain-of-thought", "latent reasoning", "causal", "counterfactual", "spatial reasoning",
            "embodied reasoning", "fast-slow", "system 2", "verifiable", "reasoning-action",
        ],
        "weak": ["reasoning", "grounding", "interpretability", "verification"],
    },
    "memory_adaptation_agents": {
        "strong": [
            "long-horizon memory", "long-term memory", "kv cache", "test-time training", "test-time adaptation",
            "fast weights", "linear attention", "looped transformer", "agent harness", "agentic",
            "skill library", "continual learning", "test-time scaling", "test-time search",
        ],
        "weak": ["memory", "long-context", "streaming", "tool use", "long-horizon"],
    },
    "rl_data_rewards": {
        "strong": [
            "reinforcement learning", "rlvr", "grpo", "ppo", "preference optimization", "dpo", "reward model",
            "reward hacking", "data scaling", "offline rl", "on-policy distillation", "reward learning",
        ],
        "weak": ["reward", "synthetic data", "human video", "self-improvement", "data engine"],
    },
    "evaluation_science": {
        "strong": [
            "benchmark", "closed-loop evaluation", "failure mode", "failure modes", "shortcut", "negative result",
            "audit", "sim-to-real gap", "out-of-distribution", "meta-analysis", "evaluation protocol",
        ],
        "weak": ["robustness", "diagnostic", "rethinking", "pitfall", "generalization"],
    },
}

DEFAULT_TRIAGE_POLICY = {
    "axis_weights": {"driving": 1.6, "robotics": 1.0},
    "default_axis_weight": 0.7,
    "strong_hit": 3.0,
    "extra_strong_hit": 1.0,
    "weak_hit": 0.5,
    "max_hits_per_axis": 4,
    "hf_bonus": 1.0,
    "awesome_bonus": 1.0,
    "window_days": 21,
    "shortlist_size": 250,
    "min_driving_share": 0.35,
    "max_backfill_share": 0.1,
}


def _compile(terms: list[str]) -> re.Pattern | None:
    """普通词按整词匹配；以 ``re:`` 开头的条目按正则匹配（用于“driving + 名词”这类开放短语）。"""
    if not terms:
        return None
    parts = []
    for term in sorted(set(terms), key=len, reverse=True):
        parts.append(term[3:] if term.startswith("re:") else re.escape(term.lower()))
    return re.compile(rf"(?<![a-z0-9])(?:{'|'.join(parts)})(?![a-z0-9])")


def load_policy(profile: dict | None) -> dict:
    policy = dict(DEFAULT_TRIAGE_POLICY)
    overrides = ((profile or {}).get("selection_policy") or {}).get("triage") or {}
    for key, value in overrides.items():
        if key == "axis_weights":
            policy["axis_weights"] = {**DEFAULT_TRIAGE_POLICY["axis_weights"], **value}
        elif key != "rule":
            policy[key] = value
    return policy


def axis_hits(text: str, patterns: dict = DEFAULT_AXIS_PATTERNS) -> dict[str, dict[str, list[str]]]:
    """返回各轴命中的 strong / weak 词；weak 仅在同轴 strong 命中时保留。"""
    lowered = text.lower()
    result: dict[str, dict[str, list[str]]] = {}
    for axis, groups in patterns.items():
        strong_re, weak_re = _compile(groups.get("strong", [])), _compile(groups.get("weak", []))
        strong = sorted(set(strong_re.findall(lowered))) if strong_re else []
        if not strong:
            continue
        weak = sorted(set(weak_re.findall(lowered))) if weak_re else []
        result[axis] = {"strong": strong, "weak": [w for w in weak if w not in strong]}
    return result


def relevance_score(hits: dict, policy: dict) -> float:
    total = 0.0
    weights = policy["axis_weights"]
    cap = int(policy["max_hits_per_axis"])
    for axis, found in hits.items():
        strong = found["strong"][:cap]
        weak = found["weak"][:cap]
        axis_score = (policy["strong_hit"] + policy["extra_strong_hit"] * (len(strong) - 1)
                      + policy["weak_hit"] * len(weak))
        total += axis_score * float(weights.get(axis, policy["default_axis_weight"]))
    return round(total, 3)


def _parse_time(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        return datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return None


def base_id(paper_id: str) -> str:
    return re.sub(r"v\d+$", "", str(paper_id or ""))


def in_window(paper: dict, window_start: datetime) -> bool:
    stamps = [_parse_time(paper.get("published")), _parse_time(paper.get("updated"))]
    stamps = [s for s in stamps if s is not None]
    return bool(stamps) and max(stamps) >= window_start


def published_in_window(paper: dict, window_start: datetime) -> bool:
    published = _parse_time(paper.get("published"))
    return published is not None and published >= window_start


def rank_candidates(papers: list[dict], profile: dict | None = None, *, now: datetime | None = None,
                    hf_ids: set[str] | None = None, awesome_ids: set[str] | None = None) -> dict:
    """按相关度排序并生成平衡后的候选清单。返回 {"shortlist": [...], "dropped": [...], "policy": {...}}。"""
    policy = load_policy(profile)
    now = now or datetime.now(timezone.utc)
    window_start = now - timedelta(days=int(policy["window_days"]))
    hf_ids = {base_id(x) for x in (hf_ids or set())}
    awesome_ids = {base_id(x) for x in (awesome_ids or set())}

    scored: list[dict] = []
    dropped: list[dict] = []
    for paper in papers:
        hits = axis_hits(f"{paper.get('title', '')}\n{paper.get('abstract', '')}")
        if not hits:
            dropped.append({"id": paper.get("id"), "title": paper.get("title"), "reason": "no_axis_match"})
            continue
        bid = base_id(paper.get("id"))
        score = relevance_score(hits, policy)
        signals = []
        if bid in hf_ids:
            score += float(policy["hf_bonus"])
            signals.append("hf_daily")
        if bid in awesome_ids:
            score += float(policy["awesome_bonus"])
            signals.append("awesome_list")
        backfill = not published_in_window(paper, window_start)
        scored.append({
            "id": paper.get("id"),
            "title": paper.get("title"),
            "published": paper.get("published"),
            "categories": paper.get("categories", []),
            "triage_score": round(score, 3),
            "axes": sorted(hits),
            "matched_terms": hits,
            "discovery_signals": signals,
            "backfill": backfill,
            "is_driving": "driving" in hits,
        })

    scored.sort(key=lambda row: (row["triage_score"], row.get("published") or ""), reverse=True)
    size = int(policy["shortlist_size"])
    max_backfill = int(size * float(policy["max_backfill_share"]))
    min_driving = int(round(size * float(policy["min_driving_share"])))

    fresh = [row for row in scored if not row["backfill"]]
    backfill = [row for row in scored if row["backfill"]][:max_backfill]
    pool = fresh + backfill
    pool.sort(key=lambda row: (row["triage_score"], row.get("published") or ""), reverse=True)

    driving_pool = [row for row in pool if row["is_driving"]]
    reserved = driving_pool[:min_driving]
    reserved_ids = {row["id"] for row in reserved}
    rest = [row for row in pool if row["id"] not in reserved_ids]
    shortlist = reserved + rest[:max(0, size - len(reserved))]
    shortlist.sort(key=lambda row: (row["triage_score"], row.get("published") or ""), reverse=True)
    for rank, row in enumerate(shortlist, 1):
        row["triage_rank"] = rank

    shortlisted = {row["id"] for row in shortlist}
    for row in scored:
        if row["id"] not in shortlisted:
            reason = "backfill_cap" if row["backfill"] and row not in backfill else "below_shortlist_cut"
            dropped.append({"id": row["id"], "title": row["title"], "reason": reason,
                            "triage_score": row["triage_score"]})
    return {
        "generated_at": now.isoformat(),
        "window_start": window_start.isoformat(),
        "total_candidates": len(papers),
        "matched": len(scored),
        "shortlist_size": len(shortlist),
        "driving_in_shortlist": sum(row["is_driving"] for row in shortlist),
        "backfill_in_shortlist": sum(row["backfill"] for row in shortlist),
        "policy": policy,
        "shortlist": shortlist,
        "dropped": dropped,
    }


def _read_ids(path: Path | None, key: str = "id") -> set[str]:
    if not path or not path.exists():
        return set()
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        return {str(x) for values in data.values() for x in (values if isinstance(values, list) else [values])}
    return {str(item.get(key) if isinstance(item, dict) else item) for item in data}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--candidates", type=Path, required=True, help="arXiv 候选 JSON 列表")
    parser.add_argument("--out", type=Path, required=True, help="输出 shortlist JSON")
    parser.add_argument("--hf", type=Path, help="HF Daily JSON（含 id）")
    parser.add_argument("--awesome", type=Path, help="Awesome 清单 JSON（{来源: [id,...]}）")
    parser.add_argument("--profile", type=Path, default=PROFILE_PATH)
    parser.add_argument("--day", help="运行日 YYYYMMDD（北京时间），默认当前时间")
    args = parser.parse_args(argv)

    papers = json.loads(args.candidates.read_text(encoding="utf-8"))
    profile = json.loads(args.profile.read_text(encoding="utf-8")) if args.profile.exists() else {}
    now = None
    if args.day:
        now = datetime.strptime(args.day, "%Y%m%d").replace(hour=23, minute=59, tzinfo=timezone(timedelta(hours=8)))
    report = rank_candidates(papers, profile, now=now, hf_ids=_read_ids(args.hf), awesome_ids=_read_ids(args.awesome))
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"候选 {report['total_candidates']} → 命中 {report['matched']} → 清单 {report['shortlist_size']}"
          f"（驾驶 {report['driving_in_shortlist']}，旧作 {report['backfill_in_shortlist']}）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
