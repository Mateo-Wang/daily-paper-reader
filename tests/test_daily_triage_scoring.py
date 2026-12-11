from datetime import datetime, timezone
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import codex_daily as daily
from daily_scoring import gate_daily_papers, score_distribution_warnings
from daily_triage import axis_hits, rank_candidates

NOW = datetime(2026, 12, 5, 12, tzinfo=timezone.utc)


def cand(pid, title, abstract="", published="2026-12-03T00:00:00Z", categories=("cs.CV",)):
    return {"id": pid, "title": title, "abstract": abstract, "published": published,
            "updated": published, "categories": list(categories)}


def scored(pid, q, i, f, tags=("robotics",), rec="worth_reading", published="2026-12-03T00:00:00Z", **extra):
    return {"id": pid, "title": pid, "recommendation": rec, "published": published,
            "score_components": {"research_quality": q, "method_inspiration": i, "field_fit": f},
            "llm_score": 9.9, "llm_tags": [f"query:{t}" for t in tags], **extra}


# ---------------- 初筛 ----------------

def test_weak_driving_terms_need_a_strong_driving_term():
    assert "driving" not in axis_hits("Traffic sign classification with radar features")
    hits = axis_hits("End-to-end driving with lane-aware BEV planning on NAVSIM")
    assert "driving" in hits and "lane" in hits["driving"]["weak"]


def test_robotics_category_gets_no_bonus_over_equally_relevant_driving():
    papers = [
        cand("2612.00001v1", "A world model for robot manipulation", categories=("cs.RO",)),
        cand("2612.00002v1", "A world model for autonomous driving", categories=("cs.CV",)),
    ]
    report = rank_candidates(papers, {}, now=NOW)
    first = report["shortlist"][0]
    assert first["id"] == "2612.00002v1"  # 驾驶权重 1.6 > 机器人 1.0，分类不加分


def test_driving_share_is_reserved_in_shortlist():
    robots = [cand(f"2612.1{i:04d}v1", f"Humanoid dexterous manipulation VLA benchmark {i}",
                   "robot robotic grasping bimanual embodied sim-to-real") for i in range(30)]
    drives = [cand(f"2612.2{i:04d}v1", f"Driving study {i}", "autonomous driving") for i in range(10)]
    profile = {"selection_policy": {"triage": {"shortlist_size": 10, "min_driving_share": 0.4}}}
    report = rank_candidates(robots + drives, profile, now=NOW)
    assert report["shortlist_size"] == 10
    assert report["driving_in_shortlist"] >= 4


def test_old_papers_are_flagged_and_capped():
    fresh = [cand(f"2612.3{i:04d}v1", f"Autonomous driving world model {i}") for i in range(20)]
    # 旧作相关度更高，也只能占 10% 名额
    old = [cand(f"2405.0{i:04d}v1", f"Autonomous driving world model old {i}",
                "NAVSIM nuScenes CARLA closed-loop benchmark JEPA", published="2024-05-01T00:00:00Z")
           for i in range(10)]
    profile = {"selection_policy": {"triage": {"shortlist_size": 20, "max_backfill_share": 0.1}}}
    report = rank_candidates(fresh + old, profile, now=NOW)
    assert report["backfill_in_shortlist"] == 2
    assert any(d["reason"] == "backfill_cap" for d in report["dropped"])


def test_hf_signal_is_a_small_bonus_not_a_ranking_override():
    papers = [cand("2612.00011v1", "Robot manipulation"),
              cand("2612.00012v1", "Autonomous driving world model benchmark on NAVSIM")]
    report = rank_candidates(papers, {}, now=NOW, hf_ids={"2612.00011"})
    assert report["shortlist"][0]["id"] == "2612.00012v1"


# ---------------- 打分闸门 ----------------

POLICY = {"selection_policy": {
    "intake_min_score": 8.0, "intake_min_field_fit": 7.5, "daily_intake_max": 3,
    "driving_reserved_slots": 1, "backfill_window_days": 30, "backfill_daily_max": 1,
    "require_score_components": True,
}}


def test_gate_recomputes_score_instead_of_trusting_llm_score():
    accepted, rejected = gate_daily_papers([scored("a", 7.0, 7.0, 9.0)], POLICY, now=NOW)
    assert not accepted and "below_intake_min_score" in rejected[0]["reason"]


def test_gate_rejects_low_field_fit_and_missing_components():
    low_fit = scored("a", 9.0, 9.0, 7.0)
    no_comp = {"id": "b", "recommendation": "strong", "llm_score": 9.5}
    accepted, rejected = gate_daily_papers([low_fit, no_comp], POLICY, now=NOW)
    reasons = {r["id"]: r["reason"] for r in rejected}
    assert not accepted
    assert "field_fit" in reasons["a"] and reasons["b"] == "missing_or_invalid_score_components"


def test_gate_caps_daily_intake_and_reserves_driving_slot():
    papers = [scored(f"r{i}", 9.0 - i * 0.1, 9.0, 8.5) for i in range(5)]
    papers.append(scored("d", 8.1, 8.1, 8.5, tags=("driving",)))
    accepted, rejected = gate_daily_papers(papers, POLICY, now=NOW)
    assert len(accepted) == 3 and "d" in {p["id"] for p in accepted}
    assert sum(r["reason"].startswith("daily_intake_cap") for r in rejected) == 3


def test_gate_requires_reason_for_old_papers_and_caps_them():
    old_no_reason = scored("o1", 9, 9, 9, published="2025-12-01T00:00:00Z")
    old_a = scored("o2", 9, 9, 9, published="2025-12-01T00:00:00Z", backfill_reason="种子工作的直接前作")
    old_b = scored("o3", 8.9, 9, 9, published="2025-11-01T00:00:00Z", backfill_reason="对照基线")
    accepted, rejected = gate_daily_papers([old_no_reason, old_a, old_b], POLICY, now=NOW)
    reasons = {r["id"]: r["reason"] for r in rejected}
    assert [p["id"] for p in accepted] == ["o2"] and accepted[0]["is_backfill"]
    assert reasons == {"o1": "backfill_without_reason", "o3": "backfill_daily_cap"}


def test_gate_is_backward_compatible_without_new_policy_keys():
    accepted, rejected = gate_daily_papers([scored("a", 7.0, 7.0, 6.0)], {"selection_policy": {}}, now=NOW)
    assert [p["id"] for p in accepted] == ["a"] and not rejected


def test_inflation_warning():
    papers = [{"llm_score": s} for s in (8.4, 8.5, 8.6, 8.7, 8.8)]
    warnings = score_distribution_warnings(papers, {"selection_policy": {}})
    assert warnings and "通胀" in warnings[0]


def test_assign_daily_tiers_uses_gate_and_keeps_priority_rules():
    profile = {"selection_policy": {**POLICY["selection_policy"], "priority_reading_daily_max": 1,
                                    "priority_reading_min_score": 8.5}}
    papers = [scored("a", 9.0, 9.0, 9.0), scored("b", 8.2, 8.2, 8.0), scored("c", 6.0, 6.0, 9.0)]
    result = daily.assign_daily_tiers(papers, profile)
    assert [(p["id"], p["intake_tier"]) for p in result] == [("a", "priority_reading"), ("b", "regular_intake")]
    assert daily.LAST_GATE_REPORT["rejected"][0]["id"] == "c"


def test_driving_noun_phrases_count_but_driving_force_does_not():
    assert "driving" in axis_hits("Closed-loop self-correction for world-action driving models")
    assert "driving" in axis_hits("Seoul Drive Model: Turning Real-World Streets into Programmable Driving Worlds")
    assert "driving" not in axis_hits("The key driving force behind scaling laws")
    # 回归测试：避免非驾驶论文因 driving this / driving premature / driving performance 冒充驾驶
    assert "driving" not in axis_hits("MobileRUA: household mobile manipulation, driving this progress forward")
    assert "driving" not in axis_hits("Beyond Debate Collapse: driving premature consensus in multi-agent debate")
    assert "driving" not in axis_hits("HARP improves robot manipulation policies, driving performance gains")


def test_core_foundation_papers_are_not_dropped_and_axis_leaders_populated():
    papers = [
        cand("2612.15428", "π²-Flow: Analyzing and Improving π-Flow", "Fast one-step rectified flow analysis"),
        cand("2612.15118", "How Native Are Native Vision-Language Models?", "Diagnostic study of native multimodal models"),
        cand("2612.16102", "Don't Waste Tokens: Relaxed Resampling Speculative Decoding", "Lossless inference speedup"),
        cand("2612.14810", "Tube Certified Motion Planning with Bounded Disturbances", "Formal safety certificates"),
        cand("2612.14306", "WOLF: Monocular Visual-Wheel Odometry", "Foundation model odometry"),
        cand("2612.99999", "Creative Title Without Keywords", "Novel breakthrough in physics simulation"),
    ]
    report = rank_candidates(
        papers,
        {},
        now=NOW,
        hf_meta={"2612.99999": {"id": "2612.99999", "upvotes": 85}},
    )
    shortlisted_ids = {row["id"] for row in report["shortlist"]}
    for pid in ("2612.15428", "2612.15118", "2612.16102", "2612.14810", "2612.14306"):
        assert pid in shortlisted_ids, f"expected {pid} to be recalled"
    assert "action_realtime" in report["axis_leaders"]
    assert any(w["id"] == "2612.99999" and w["status"] == "no_axis_match" for w in report["hf_watchlist"])


def test_x_social_ids_receive_signal_and_appear_in_x_watchlist():
    papers = [
        cand("2612.77777", "Driving World Model from X", "autonomous driving world model"),
        cand("2612.77778", "Mystery Release Spotted on X", "brand new architecture without keywords"),
    ]
    report = rank_candidates(papers, {}, now=NOW, x_ids={"2612.77777", "2612.77778"})
    by_id = {row["id"]: row for row in report["shortlist"]}
    assert "x_social" in by_id["2612.77777"]["discovery_signals"]
    watch = {w["id"]: w["status"] for w in report["x_watchlist"]}
    assert watch["2612.77777"] == "shortlisted"
    assert watch["2612.77778"] == "no_axis_match"
