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
import hashlib
import json
import unicodedata
from collections import Counter
from functools import lru_cache
from itertools import zip_longest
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
            "drivelm", "openscene", "ego planning", "traffic simulation", "ego trajectory", "highway driving", "urban driving", "autonomous-driving",
            # 精确限定“driving + 真实驾驶名词”，避免把 driving this / driving performance / driving premature 误判为驾驶
            r"re:driving[ -](?:worlds?|polic(?:y|ies)|scenes?|models?|simulators?|simulations?|videos?|scenarios?|agents?|vlas?|vlms?|behaviors?|planners?|planning|benchmarks?|datasets?|trajector(?:y|ies)|environments?|stacks?|systems?|maneuvers?|decisions?|control|perception|prediction|safety|skills?|scores?|experiments?)",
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
            "loco-manipulation", "mobile manipulator", "mobile manipulation", "visuomotor",
            "egocentric", "vision-language navigation", "contact-rich", "tactile sensing", "robotics", "embodied navigation", "whole-body",
        ],
        "weak": ["tactile", "locomotion", "navigation", "gripper", "end-effector", "policy learning"],
    },
    "representation_geometry": {
        "strong": [
            "3d reconstruction", "4d reconstruction", "gaussian splatting", "3dgs", "4d gaussian", "scene flow",
            "point tracking", "depth estimation", "slam", "spatial intelligence", "spatial understanding",
            "self-supervised", "point cloud", "feed-forward reconstruction", "feed-forward 3d", "vggt", "dinov",
            "representation learning", "visual odometry", "visual-wheel odometry", "3d tracking", "3d object tracking",
            "native vision-language", "vision-language model", "vision-language models", "multimodal embedding",
        ],
        "weak": ["multi-view", "multiview", "pose estimation", "odometry", "occupancy", "geometry"],
    },
    "generative_dynamics": {
        "strong": [
            "world model", "world models", "world-action", "world action model", "world action models",
            "world simulator", "world simulation", "4d world", "neural simulator", "jepa", "video generation",
            "video diffusion", "video prediction", "action-conditioned", "latent dynamics", "generative simulation", "latent prediction", "world generation",
            "interactive world", "video world model",
        ],
        "weak": ["dynamics model", "future prediction", "diffusion", "simulator"],
    },
    "action_realtime": {
        "strong": [
            "flow matching", "rectified flow", "pi-flow", "π-flow", "meanflow", "consistency model",
            "action chunking", "diffusion policy", "action tokenizer", "action tokenization", "one-step generation",
            "real-time control", "asynchronous execution", "control barrier", "whole-body control",
            "inference latency", "speculative decoding", "certified motion planning", "safety certificate",
            "safety certificates", "duplex inference", "streaming video",
        ],
        "weak": ["real-time", "latency", "distillation", "mpc", "quantization", "motion planning"],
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
            "long-horizon memory", "long-term memory", "episodic memory", "working memory", "competing memories",
            "memory-augmented", "kv cache", "test-time training", "test-time adaptation", "test-time compute",
            "fast weights", "linear attention", "state space model", "state-space model", "mamba",
            "looped transformer", "agent harness", "agentic", "skill library", "continual learning",
            "test-time scaling", "test-time search",
        ],
        "weak": ["memory", "long-context", "streaming", "tool use", "long-horizon"],
    },
    "rl_data_rewards": {
        "strong": [
            "reinforcement learning", "reinforcement fine-tuning", "rlvr", "grpo", "ppo", "preference optimization",
            "dpo", "reward model", "process reward", "verifiable reward", "verifiable rewards", "reward hacking",
            "data scaling", "offline rl", "online rl", "real-world rl", "on-policy distillation",
            "reward learning", "post-training", "self-distillation", "continual self-improvement",
        ],
        "weak": ["reward", "synthetic data", "human video", "self-improvement", "data engine"],
    },
    "evaluation_science": {
        "strong": [
            "benchmark", "closed-loop evaluation", "failure mode", "failure modes", "failure analysis",
            "shortcut", "negative result", "audit", "sim-to-real gap", "out-of-distribution", "meta-analysis",
            "evaluation protocol", "red-teaming", "stress testing", "stress-testing", "adversarial robustness",
            "diagnostic benchmark",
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
    "title_strong_bonus": 1.5,
    "max_title_bonus_axes": 2,
    "max_hits_per_axis": 4,
    "hf_bonus": 1.0,
    "awesome_bonus": 1.0,
    "x_bonus": 1.0,
    "window_days": 21,
    "shortlist_size": 250,
    "min_driving_share": 0.35,
    "min_per_axis": 8,
    "max_backfill_share": 0.1,
}


@lru_cache(maxsize=128)
def _compile(terms: tuple[str, ...]) -> re.Pattern | None:
    """普通词按整词匹配；以 ``re:`` 开头的条目按正则匹配（用于“driving + 名词”这类开放短语）。"""
    if not terms:
        return None
    parts = []
    for term in sorted(set(terms), key=lambda term: (-len(term), term)):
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
    # 去掉 LaTeX 行内公式美元符，避免 "$π$-Flow" / "$\\pi_0$" 这类写法被边界符号阻断匹配
    lowered = unicodedata.normalize("NFKC", text).replace("$", "").lower()
    lowered = re.sub(r"[‐‑–—−]", "-", lowered)
    lowered = re.sub(r"\s+", " ", lowered)
    result: dict[str, dict[str, list[str]]] = {}
    for axis, groups in patterns.items():
        strong_re, weak_re = _compile(tuple(groups.get("strong", []))), _compile(tuple(groups.get("weak", [])))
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
        dt = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def base_id(paper_id: str) -> str:
    return re.sub(r"v\d+$", "", str(paper_id or "").strip())


def in_window(paper: dict, window_start: datetime) -> bool:
    stamps = [_parse_time(paper.get("published")), _parse_time(paper.get("updated"))]
    stamps = [s for s in stamps if s is not None]
    return bool(stamps) and max(stamps) >= window_start


def published_in_window(paper: dict, window_start: datetime) -> bool:
    published = _parse_time(paper.get("published"))
    return published is not None and published >= window_start


def _watch_terms(profile: dict, policy: dict) -> re.Pattern | None:
    # Only use distinctive seed names. Generic one-word names like FAST are ambiguous.
    terms = list(policy.get("watch_terms", []))
    for work in profile.get("seed_works", []):
        for part in work.get("title", "").split(" / "):
            if re.fullmatch(r"[a-zA-Z0-9.-]+(?: [a-zA-Z0-9.-]+){0,3}", part) and len(part) >= 6:
                terms.append(part)
    return _compile(tuple(t.strip()
                          for t in terms if t.strip() and not t.startswith("re:")))


def _axis_order(pool: list[dict], axis: str) -> list[dict]:
    """Rank evidence on this axis alone. Cross-axis keyword volume must not win every list."""
    rows = [r for r in pool if axis in r["axes"]]
    frequency = Counter(term for row in rows for term in row["matched_terms"][axis]["strong"])

    def strength(row):
        terms = row["matched_terms"][axis]
        title = row["title_terms"].get(axis, [])
        rare = max((1 / frequency[w] ** 0.5 for w in title), default=0)
        external = set(row["discovery_signals"]) - {"title_hit"}
        return (bool(title), bool(row["watch_matches"]), min(2, len(external)),
                rare, min(3, len(terms["strong"])), min(2, len(terms["weak"])),
                row["published"] or "", row["id"])
    return sorted(rows, key=strength, reverse=True)


def _focus_topic(title: str, abstract: str, hits: dict) -> str:
    """Find specialist papers without adding keyword bonuses to the base ranking."""
    name = re.sub(r"[‐‑–—−-]", " ", title.lower())
    if re.search(r"\bworld action model(?:s|ing|ling)?\b", name):
        return "wam"
    if "vision language action" in name:
        return "vla"
    # Bare acronyms (e.g. the Very Large Array) and generic latency are ambiguous.
    if not re.search(r"\b(?:robot\w*|manipulation|visuomotor|driving|action chunks?|embodied)\b",
                     f"{name} {abstract}", re.I):
        return ""
    if re.search(r"\bwams?\b", name):
        return "wam"
    if re.search(r"\bvlas?\b", name):
        return "vla"
    if not {"robotics", "driving"}.intersection(hits):
        return ""
    control = r"\b(?:control\w*|policy|policies|execution|robot\w*|actions?|planning|manipulation|locomotion)\b"
    timing = (r"\b(?:real time|low latency|action chunk\w*|execution horizons?|"
              r"asynchronous (?:control|execution|inference)|speculative inference)\b")
    if re.search(control, name) and re.search(timing, name):
        return "realtime"
    return ""


def rank_candidates(papers: list[dict], profile: dict | None = None, *, now: datetime | None = None,
                    hf_ids: set[str] | None = None, awesome_ids: set[str] | None = None,
                    hf_meta: dict[str, dict] | None = None, x_ids: set[str] | None = None) -> dict:
    """按相关度排序并生成平衡后的候选清单。返回 {"shortlist": [...], "dropped": [...], "axis_leaders": {...}, "hf_watchlist": [...], "x_watchlist": [...], "policy": {...}}。"""
    policy = load_policy(profile)
    now = now or datetime.now(timezone.utc)
    window_start = now - timedelta(days=int(policy["window_days"]))
    hf_meta_norm: dict[str, dict] = {base_id(k): v for k, v in (hf_meta or {}).items()}
    hf_ids = {base_id(x) for x in (hf_ids or set())} | set(hf_meta_norm)
    awesome_ids = {base_id(x) for x in (awesome_ids or set())}
    x_ids_norm = {base_id(x) for x in (x_ids or set())}
    watch = _watch_terms(profile or {}, policy)
    # A multi-source paper gets one review slot, using its freshest metadata.
    unique = {}
    for paper in papers:
        bid = base_id(paper.get("id"))
        if not bid:
            raise ValueError("Candidate missing id")
        previous = unique.get(bid, {})
        channels = set(previous.get("fetch_channels") or []) | set(paper.get("fetch_channels") or [])
        if "x_social" in channels:
            x_ids_norm.add(bid)
        if "hf_daily" in channels:
            hf_ids.add(bid)
        if "awesome_feed" in channels:
            awesome_ids.add(bid)
        newest = max((paper, previous), key=lambda p: p.get("updated") or p.get("published") or "")
        unique[bid] = dict(newest, fetch_channels=sorted(channels))
    papers = list(unique.values())
    title_bonus = float(policy.get("title_strong_bonus", 1.5))
    max_title_axes = int(policy.get("max_title_bonus_axes", 2))

    leads = []
    focus = {}
    scored: list[dict] = []
    dropped: list[dict] = []
    hf_watchlist: list[dict] = []
    x_watchlist: list[dict] = []
    for paper in papers:
        title = paper.get("title", "") or ""
        abstract = paper.get("abstract", "") or ""
        bid = base_id(paper.get("id"))
        hits = axis_hits(f"{title}\n{abstract}")
        channels = set(paper["fetch_channels"])
        topic = _focus_topic(title, abstract, hits)
        if topic:
            focus[paper["id"]] = topic
        watch_matches = sorted(set(watch.findall(title.lower()))) if watch else []
        if not hits:
            if (topic or watch_matches or channels.intersection({"manual", "lab_rss"}) or
                    (bid in x_ids_norm and (bid in hf_ids or bid in awesome_ids))):
                leads.append({"id": paper["id"], "title": title, "watch_matches": watch_matches,
                              "channels": sorted(channels), "reason": "verify_topic_before_scoring"})
            dropped.append({"id": paper.get("id"), "title": title, "reason": "no_axis_match"})
            if bid in hf_ids:
                hf_watchlist.append({
                    "id": paper.get("id"),
                    "title": title,
                    "upvotes": (hf_meta_norm.get(bid) or {}).get("upvotes", 0),
                    "status": "no_axis_match",
                })
            if bid in x_ids_norm:
                x_watchlist.append({
                    "id": paper.get("id"),
                    "title": title,
                    "status": "no_axis_match",
                })
            continue
        title_hits = axis_hits(title)
        score = relevance_score(hits, policy)
        if title_hits and title_bonus > 0:
            score += title_bonus * min(len(title_hits), max_title_axes)
        signals = sorted(channels.intersection({"manual", "lab_rss", "announcement"}))
        if watch_matches:
            signals.append("tracked_title")
        if title_hits:
            signals.append("title_hit")
        if bid in hf_ids:
            score += float(policy["hf_bonus"])
            signals.append("hf_daily")
        if bid in awesome_ids:
            score += float(policy["awesome_bonus"])
            signals.append("awesome_list")
        if bid in x_ids_norm:
            score += float(policy.get("x_bonus", 1.0))
            signals.append("x_social")
        backfill = not published_in_window(paper, window_start)
        row = {
            "id": paper.get("id"),
            "title": title,
            "published": paper.get("published"),
            "categories": paper.get("categories", []),
            "triage_score": round(score, 3),
            "axes": sorted(hits),
            "title_axes": sorted(title_hits),
            "title_terms": {axis: info["strong"] for axis, info in title_hits.items()},
            "watch_matches": watch_matches,
            "targeted": any(c.startswith("targeted:") for c in channels),
            "matched_terms": hits,
            "discovery_signals": signals,
            "backfill": backfill,
            "is_driving": "driving" in hits,
        }
        if bid in hf_meta_norm and "upvotes" in hf_meta_norm[bid]:
            row["hf_upvotes"] = hf_meta_norm[bid]["upvotes"]
        scored.append(row)

    scored.sort(key=lambda row: (row["triage_score"], row.get("published") or ""), reverse=True)
    size = int(policy["shortlist_size"])
    max_backfill = int(size * float(policy["max_backfill_share"]))
    min_driving = int(round(size * float(policy["min_driving_share"])))
    min_per_axis = int(policy.get("min_per_axis", 0)) if size >= 60 else 0

    fresh = [row for row in scored if not row["backfill"]]
    backfill = [row for row in scored if row["backfill"]][:max_backfill]
    pool = fresh + backfill
    pool.sort(key=lambda row: (row["triage_score"], row.get("published") or ""), reverse=True)

    # 1. 优先保障驾驶中心方向最低占比
    driving_pool = [row for row in pool if row["is_driving"]]
    reserved = driving_pool[:min_driving]
    reserved_ids = {row["id"] for row in reserved}

    # 2. 保障 9 条轴各自的前排代表作不被多轴堆词论文挤出清单
    if min_per_axis > 0 and len(reserved) < size:
        for axis in DEFAULT_AXIS_PATTERNS:
            axis_count = sum(1 for row in reserved if axis in row["axes"])
            if axis_count >= min_per_axis:
                continue
            for row in fresh:
                if len(reserved) >= size or axis_count >= min_per_axis:
                    break
                if row["id"] not in reserved_ids and axis in row["axes"]:
                    reserved.append(row)
                    reserved_ids.add(row["id"])
                    axis_count += 1

    rest = [row for row in pool if row["id"] not in reserved_ids]
    shortlist = reserved + rest[:max(0, size - len(reserved))]
    shortlist.sort(key=lambda row: (row["triage_score"], row.get("published") or ""), reverse=True)
    # Keep the original relevance list intact. Extra slots are for abstract review
    # only, and cannot consume the deep-reading budget or displace a base candidate.
    base_count = len(shortlist)
    selected_ids = {r["id"] for r in shortlist}
    additions = []
    axis_lists = {axis: _axis_order(fresh, axis) for axis in DEFAULT_AXIS_PATTERNS}

    def rescue(row, reason):
        if row["id"] not in selected_ids:
            row["review_reason"] = reason
            additions.append(row)
            selected_ids.add(row["id"])

    depth = max(0, int(policy.get("axis_review_depth", 0)))
    for axis, ordered in axis_lists.items():
        # Give distinct named techniques a chance before repeating umbrella
        # terms such as "benchmark" or "world model" across all slots.
        representatives = {}
        for row in ordered:
            for term in row["title_terms"].get(axis, []):
                representatives.setdefault(term, row)
        for row in list(representatives.values())[:depth]:
            if axis in row["title_axes"]:
                rescue(row, "axis:" + axis)

    signals = {"hf_daily", "awesome_list", "x_social", "manual", "lab_rss", "tracked_title"}
    flagged = [r for r in fresh if r["id"] not in selected_ids and (
        (r["title_axes"] and (signals.intersection(r["discovery_signals"]) or r["targeted"]))
        or set(r["discovery_signals"]).intersection({"x_social", "lab_rss", "manual", "tracked_title"}))]
    flagged.sort(key=lambda r: ("manual" in r["discovery_signals"], bool(r["watch_matches"]),
                                "x_social" in r["discovery_signals"] or "lab_rss" in r["discovery_signals"],
                                len(signals.intersection(r["discovery_signals"])), r["targeted"],
                                r["triage_score"], r["published"] or ""), reverse=True)
    for row in flagged[:max(0, int(policy.get("signal_review_limit", 0)))]:
        rescue(row, "tracked_or_external")
    # Use the existing per-axis depth for extra abstract reviews only. Prefer new
    # titles over repeated high keyword counts, and keep every original selection.
    focus_groups = []
    for topic in ("wam", "vla", "realtime"):
        rows = [row for row in fresh if focus.get(row["id"]) == topic and row["id"] not in selected_ids]
        rows.sort(key=lambda row: row["published"], reverse=True)
        focus_groups.append(rows[:depth])
    focused = [row for group in zip_longest(*focus_groups) for row in group if row]
    for row in focused:
        rescue(row, "focus:" + focus[row["id"]])
    shortlist.extend(additions)
    for rank, row in enumerate(shortlist, 1):
        row["triage_rank"] = rank

    axis_leaders = {
        axis: [{key: row.get(key) for key in ("triage_rank", "id", "triage_score", "title")}
               | {"signals": row["discovery_signals"]} for row in ordered[:10]]
        for axis, ordered in axis_lists.items()
    }
    # Start with recent, high-relevance papers. Interleave specialist work
    # without making older, high keyword-count surveys dominate the first page.
    recent = now - timedelta(days=7)
    primary = sorted(shortlist, key=lambda r: (
        published_in_window(r, recent), not r["backfill"], r["triage_score"]), reverse=True)
    specialist = [rows[i] for i in range(10) for rows in axis_lists.values()
                  if i < len(rows) and rows[i]["id"] in selected_ids]
    review_order = {}
    for i, row in enumerate(primary):
        review_order[row["id"]] = None
        if i % 3 == 2:
            for group in (specialist, focused):
                if i // 3 < len(group):
                    review_order[group[i // 3]["id"]] = None

    # HF Daily 高赞但排名靠后（>50）或落榜的条目写入审计表，防止创意标题的大厂重磅被关键词漏掉
    shortlisted = {row["id"] for row in shortlist}
    for row in shortlist:
        bid = base_id(row["id"])
        if bid in hf_ids and row["triage_rank"] > 50:
            hf_watchlist.append({
                "id": row["id"],
                "title": row["title"],
                "upvotes": (hf_meta_norm.get(bid) or {}).get("upvotes", 0),
                "triage_rank": row["triage_rank"],
                "triage_score": row["triage_score"],
                "status": "below_top50",
            })
        if bid in x_ids_norm:
            x_watchlist.append({
                "id": row["id"],
                "title": row["title"],
                "triage_rank": row["triage_rank"],
                "triage_score": row["triage_score"],
                "status": "shortlisted",
            })
    for row in scored:
        if row["id"] not in shortlisted:
            if row["backfill"] and "announcement" in row["discovery_signals"]:
                # Recent public announcement, old submission. Leave the old-work cap intact.
                leads.append({"id": row["id"], "title": row["title"], "reason": "delayed_announcement",
                              "watch_matches": row["watch_matches"], "channels": ["announcement"]})
            reason = "backfill_cap" if row["backfill"] and row not in backfill else "below_shortlist_cut"
            dropped.append({"id": row["id"], "title": row["title"], "reason": reason,
                            "triage_score": row["triage_score"]})
            bid = base_id(row["id"])
            if bid in hf_ids:
                hf_watchlist.append({
                    "id": row["id"],
                    "title": row["title"],
                    "upvotes": (hf_meta_norm.get(bid) or {}).get("upvotes", 0),
                    "triage_score": row["triage_score"],
                    "status": reason,
                })
            if bid in x_ids_norm:
                x_watchlist.append({
                    "id": row["id"],
                    "title": row["title"],
                    "triage_score": row["triage_score"],
                    "status": reason,
                })
    hf_watchlist.sort(key=lambda item: (item.get("upvotes", 0), item.get("triage_score", 0)), reverse=True)
    x_watchlist.sort(key=lambda item: item.get("triage_score", 0), reverse=True)

    return {
        "generated_at": now.isoformat(),
        "window_start": window_start.isoformat(),
        "total_candidates": len(papers),
        "matched": len(scored),
        "shortlist_size": len(shortlist),
        "base_shortlist_size": base_count,
        "additional_review_ids": [row["id"] for row in additions],
        "review_order": list(review_order),
        "unmatched_leads": leads,
        "driving_in_shortlist": sum(row["is_driving"] for row in shortlist),
        "backfill_in_shortlist": sum(row["backfill"] for row in shortlist),
        "axis_counts": {axis: sum(1 for row in shortlist if axis in row["axes"]) for axis in DEFAULT_AXIS_PATTERNS},
        "axis_leaders": axis_leaders,
        "hf_watchlist": hf_watchlist,
        "x_watchlist": x_watchlist,
        "policy": policy,
        "shortlist": shortlist,
        "dropped": dropped,
    }


def _read_hf_meta(path: Path | None) -> dict[str, dict]:
    if not path or not path.exists():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, list):
        out: dict[str, dict] = {}
        for item in data:
            if isinstance(item, dict) and item.get("id"):
                out[base_id(item["id"])] = item
            elif isinstance(item, str):
                out[base_id(item)] = {"id": item}
        return out
    return {}


def _read_ids(path: Path | None, key: str = "id") -> set[str]:
    if not path or not path.exists():
        return set()
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        items = [x for values in data.values() for x in (values if isinstance(values, list) else [values])]
    else:
        items = list(data)
    out: set[str] = set()
    for item in items:
        val = item.get(key) if isinstance(item, dict) else item
        if val:
            out.add(str(val))
    return out


def compare_shortlists(previous: dict, current: dict, daily_state: dict) -> dict:
    """Replay against past admissions, never using them for ranking."""
    def ids(report, field):
        return {base_id(row["id"]) for row in report[field]}

    before, after = ids(previous, "shortlist"), ids(current, "shortlist")
    if (before | ids(previous, "dropped")) != (after | ids(current, "dropped")):
        raise ValueError("两次初筛的候选 ID 不一致，不能比较覆盖率")
    if previous.get("candidates_sha256") and previous["candidates_sha256"] != current["candidates_sha256"]:
        raise ValueError("两次初筛的候选内容不一致")
    admitted = {base_id(row["paper_id"]) for row in daily_state["papers"]}
    return {"historical_admissions": len(admitted), "before": len(before & admitted),
            "after": len(after & admitted), "review_delta": len(after) - len(before),
            "recovered": sorted((admitted & after) - before),
            "regressions": sorted((admitted & before) - after), "missing": sorted(admitted - after)}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--candidates", type=Path, required=True, help="arXiv 候选 JSON 列表")
    parser.add_argument("--out", type=Path, required=True, help="输出 shortlist JSON")
    parser.add_argument("--compare", type=Path, help="用旧 shortlist 与当日已收录论文离线核对覆盖率")
    parser.add_argument("--hf", type=Path, help="HF Daily JSON（含 id）")
    parser.add_argument("--awesome", type=Path, help="Awesome 清单 JSON（{来源: [id,...]}）")
    parser.add_argument("--x-ids", type=Path, help="Twitter/X 线索提取到的 arXiv ID JSON")
    parser.add_argument("--profile", type=Path, default=PROFILE_PATH)
    parser.add_argument("--day", help="运行日 YYYYMMDD（北京时间），默认当前时间")
    args = parser.parse_args(argv)

    raw = args.candidates.read_bytes()
    papers = json.loads(raw)
    profile = json.loads(args.profile.read_text(encoding="utf-8")) if args.profile.exists() else {}
    now = None
    if args.day:
        now = datetime.strptime(args.day, "%Y%m%d").replace(hour=23, minute=59, tzinfo=timezone(timedelta(hours=8)))
    folder = args.candidates.parent
    hf_meta = _read_hf_meta(args.hf or folder / "hf_daily.json")
    report = rank_candidates(
        papers,
        profile,
        now=now,
        hf_ids=set(hf_meta),
        awesome_ids=_read_ids(args.awesome or folder / "awesome_ids.json"),
        hf_meta=hf_meta,
        x_ids=_read_ids(args.x_ids or folder / "x_ids.json"),
    )
    report["candidates_sha256"] = hashlib.sha256(raw).hexdigest()
    manifest_path = folder / "fetch_manifest.json"
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if (manifest.get("unseen_candidates") != len(papers)
                or (args.day and args.day != manifest.get("day"))
                or manifest.get("candidates_sha256", report["candidates_sha256"]) != report["candidates_sha256"]):
            raise ValueError("候选文件与抓取清单不匹配，请检查运行目录与日期")
        report["coverage_gaps"] = manifest.get("coverage_gaps", [])
        report["source_warnings"] = manifest.get("source_warnings", [])
    if args.compare:
        if not args.day or args.compare.resolve() == args.out.resolve():
            parser.error("回放需要 --day，并将 --out 指向不同于原清单的路径")
        state_file = ROOT / "docs" / args.day[:6] / args.day[6:] / "_daily_state.json"
        reference = json.loads(state_file.read_text(encoding="utf-8"))
        if reference["date"] != args.day:
            raise ValueError("回放日期与日报不匹配")
        previous = json.loads(args.compare.read_text(encoding="utf-8"))
        report["replay"] = compare_shortlists(previous, report, reference)
        print(json.dumps(report["replay"], ensure_ascii=False))
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        f"候选 {report['total_candidates']} → 命中 {report['matched']} → 清单 {report['shortlist_size']}"
        f"（新增复核 {len(report['additional_review_ids'])}，待核线索 {len(report['unmatched_leads'])}，"
        f"抓取缺口 {len(report.get('coverage_gaps', []))}，驾驶 {report['driving_in_shortlist']}，旧作 {report['backfill_in_shortlist']}，"
        f"HF 复核 {len(report['hf_watchlist'])}，X 线索 {len(report['x_watchlist'])}）"
    )
    print("请按 review_order 查看摘要，逐项核对 additional_review_ids、unmatched_leads 和 revisions.json。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
