"""每日入库闸门：在 Agent 打完三维分后，用代码统一复算、校验并截断。

Agent 手写的分数不可信任为“已校准”：2026-11-28~12-05 的 361 篇最低 7.56、中位 8.48，
入库门槛 6.0 形同虚设。本模块不改 Agent 的维度分，只做三件事：
1. 用画像权重重新计算总分（不信任外部传入的 llm_score）；
2. 硬门槛：总分、领域契合度、推荐等级、旧作标注；
3. 每日上限 + 驾驶保留名额，按总分横向截断，输出被拒原因供审计。

所有新门槛只在画像 selection_policy 中显式配置时生效，未配置时保持旧行为。
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone

DIMENSIONS = ("research_quality", "method_inspiration", "field_fit")
RECOMMENDED = ("strong", "worth_reading")


def _weights(policy: dict) -> dict[str, float]:
    raw = policy.get("score_weights") or {}
    weights = {
        "research_quality": float(raw.get("research_quality", 0.4)),
        "method_inspiration": float(raw.get("method_inspiration", 0.4)),
        "field_fit": float(raw.get("field_fit", 0.2)),
    }
    if any(w < 0 for w in weights.values()) or not 0.999 <= sum(weights.values()) <= 1.001:
        raise ValueError("综合评分权重必须非负且总和为1。")
    return weights


def _components(paper: dict) -> dict[str, float] | None:
    comps = paper.get("score_components") or {}
    try:
        values = {key: float(comps[key]) for key in DIMENSIONS}
    except (KeyError, TypeError, ValueError):
        return None
    if any(not 0 <= v <= 10 for v in values.values()):
        return None
    return values


def _parse_time(value) -> datetime | None:
    if not value:
        return None
    try:
        parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return None
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=timezone.utc)


def _is_driving(paper: dict) -> bool:
    tags = [str(t).removeprefix("query:") for t in paper.get("llm_tags", [])]
    return "driving" in tags


def gate_daily_papers(papers: list[dict], profile: dict, *, now: datetime | None = None) -> tuple[list[dict], list[dict]]:
    """返回 (入选, 被拒)。入选列表按总分降序；每篇写回复算后的 llm_score。"""
    policy = profile.get("selection_policy", {}) or {}
    weights = _weights(policy)
    intake_floor = float(policy.get("intake_min_score", 6.0))
    quality_floor = policy.get("intake_min_quality")
    fit_floor = policy.get("intake_min_field_fit")
    daily_max = policy.get("daily_intake_max")
    driving_reserved = int(policy.get("driving_reserved_slots", 0) or 0)
    backfill_days = policy.get("backfill_window_days")
    backfill_max = policy.get("backfill_daily_max")
    now = now or datetime.now(timezone.utc)

    accepted: list[dict] = []
    rejected: list[dict] = []

    def reject(paper: dict, reason: str) -> None:
        rejected.append({"id": paper.get("id"), "title": paper.get("title"), "reason": reason,
                         "llm_score": paper.get("llm_score")})

    for paper in papers:
        if paper.get("recommendation") not in RECOMMENDED:
            reject(paper, "recommendation_not_admitted")
            continue
        comps = _components(paper)
        if comps is None:
            # 旧流程（Codex 结构化输出）总是带维度分；缺失说明是手写记录，不予入库。
            if ("score_components" in paper or policy.get("require_score_components")
                    or quality_floor is not None or fit_floor is not None):
                reject(paper, "missing_or_invalid_score_components")
                continue
            score = float(paper.get("llm_score", 0))
        else:
            score = round(sum(comps[k] * weights[k] for k in DIMENSIONS), 2)
            paper["llm_score"] = score
        if score < intake_floor:
            reject(paper, f"below_intake_min_score({score}<{intake_floor})")
            continue
        if quality_floor is not None and comps["research_quality"] < float(quality_floor):
            reject(paper, f"below_intake_min_quality({comps['research_quality']}<{quality_floor})")
            continue
        if fit_floor is not None and comps is not None and comps["field_fit"] < float(fit_floor):
            reject(paper, f"below_intake_min_field_fit({comps['field_fit']}<{fit_floor})")
            continue
        if backfill_days is not None:
            published = _parse_time(paper.get("published"))
            is_old = published is not None and published < now - timedelta(days=int(backfill_days))
            paper["is_backfill"] = bool(is_old)
            if is_old and not str(paper.get("backfill_reason") or "").strip():
                reject(paper, "backfill_without_reason")
                continue
        accepted.append(paper)

    accepted.sort(key=lambda p: (
        float(p.get("llm_score", 0)),
        float((p.get("score_components") or {}).get("research_quality", 0)),
        float((p.get("score_components") or {}).get("method_inspiration", 0)),
    ), reverse=True)

    if backfill_max is not None:
        kept, backfills = [], 0
        for paper in accepted:
            if paper.get("is_backfill"):
                if backfills >= int(backfill_max):
                    reject(paper, "backfill_daily_cap")
                    continue
                backfills += 1
            kept.append(paper)
        accepted = kept

    if daily_max is not None and len(accepted) > int(daily_max):
        cap = int(daily_max)
        reserved = [p for p in accepted if _is_driving(p)][:min(driving_reserved, cap)]
        reserved_ids = {id(p) for p in reserved}
        others = [p for p in accepted if id(p) not in reserved_ids][:cap - len(reserved)]
        keep_ids = reserved_ids | {id(p) for p in others}
        for paper in accepted:
            if id(paper) not in keep_ids:
                reject(paper, f"daily_intake_cap({cap})")
        accepted = [p for p in accepted if id(p) in keep_ids]
        accepted.sort(key=lambda p: float(p.get("llm_score", 0)), reverse=True)

    return accepted, rejected


def score_distribution_warnings(papers: list[dict], profile: dict) -> list[str]:
    """检测分数通胀：仅作提示写入日志，不改变入库结果。"""
    policy = profile.get("selection_policy", {}) or {}
    scores = sorted(float(p.get("llm_score", 0)) for p in papers if p.get("llm_score") is not None)
    if not scores:
        return []
    warnings = []
    median = scores[len(scores) // 2]
    ceiling = float(policy.get("expected_daily_median_max", 8.0))
    if median > ceiling:
        warnings.append(f"当日候选中位分 {median:.2f} 高于预期上限 {ceiling}，疑似分数通胀，请按锚点重新拉开档次。")
    high = sum(s >= 8.5 for s in scores) / len(scores)
    high_limit = float(policy.get("expected_share_at_or_above_8_5", 0.2))
    if high > high_limit:
        warnings.append(f"≥8.5 分占比 {high:.0%} 超过预期 {high_limit:.0%}。")
    return warnings
