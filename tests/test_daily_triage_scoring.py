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

def test_known_work_titles_across_research_directions():
    assert "driving" in axis_hits("NAVSIM: Data-Driven Non-Reactive Autonomous Vehicle Simulation and Benchmarking")
    assert "robotics" in axis_hits("$π_{0.5}$: a Vision‑Language‑Action Model with Open-World Generalization")
    assert "generative_dynamics" in axis_hits("V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning")


def test_rescue_preserves_base_and_keeps_unrelated_community_leads_out():
    papers = [cand("one", "Autonomous driving world model NAVSIM closed-loop benchmark"),
              cand("two", "Tactile sensing"),
              cand("three", "Bright Sky"), cand("four", "Buzz")]
    policy = {"shortlist_size": 1, "axis_review_depth": 2, "signal_review_limit": 1}
    report = rank_candidates(papers, {"selection_policy": {"triage": policy}}, now=NOW,
                             hf_ids={"three", "four"}, x_ids={"three"})
    assert report["base_shortlist_size"] == 1
    assert [row["id"] for row in report["shortlist"]] == ["one", "two"]
    assert report["additional_review_ids"] == ["two"]
    assert report["review_order"] == ["one", "two"]
    assert [row["id"] for row in report["unmatched_leads"]] == ["three"]


def test_newest_version_preserves_independent_signals():
    first = dict(cand("2612.12345v1", "Driving"), fetch_channels=["hf_daily"])
    new = dict(cand("2612.12345v2", "NAVSIM", published="2026-12-04T00:00:00Z"), fetch_channels=["x_social"])
    report = rank_candidates([new, first], now=NOW)
    assert report["review_order"] == ["2612.12345v2"]
    assert {"hf_daily", "x_social"} <= set(report["shortlist"][0]["discovery_signals"])


def test_quality_and_fit_are_independent_of_a_high_total():
    profile = {"selection_policy": {"intake_min_score": 7.6, "intake_min_quality": 7.5, "intake_min_field_fit": 7}}
    keep, rejected = gate_daily_papers([scored("weak", 7.4, 10, 10), scored("remote", 10, 10, 6.9),
                                        scored("ok", 7.5, 8, 7), {"id": "missing", "llm_score": 10,
                                        "recommendation": "strong"}], profile, now=NOW)
    assert [row["id"] for row in keep] == ["ok"]
    assert [row["reason"].split("(")[0] for row in rejected] == [
        "below_intake_min_quality", "below_intake_min_field_fit", "missing_or_invalid_score_components"]


def test_triage_does_not_mix_different_runs(tmp_path):
    import pytest
    import daily_triage
    candidates = tmp_path / "arxiv_unseen.json"
    candidates.write_text("[]")
    (tmp_path / "fetch_manifest.json").write_text('{"unseen_candidates": 0, "candidates_sha256":"wrong"}')
    with pytest.raises(ValueError, match="不匹配"):
        daily_triage.main(["--candidates", str(candidates), "--out", str(tmp_path / "shortlist.json")])


def test_agent_adds_unique_candidates_and_stops_on_partial_coverage(tmp_path, monkeypatch):
    import json
    import pytest
    import daily_fetch
    from codex_research import normalize_candidate
    rows = [dict(cand(pid, "NAVSIM evaluation"), url=f"https://arxiv.org/abs/{pid}",
                 pdf_url=f"https://arxiv.org/pdf/{pid}", authors=["Author"], fetch_channels=["manual"])
            for pid in ("2612.12345", "2612.22222")]
    manifest = {"coverage_gaps": [], "revision_leads": 0, "source_warnings": [], "candidates_sha256": "test"}
    def fetch(out_dir, **kwargs):
        out_dir.mkdir(exist_ok=True)
        (out_dir / "arxiv_unseen.json").write_text(json.dumps(rows))
        return manifest

    monkeypatch.setattr(daily_fetch, "run_fetch", fetch)
    audit = {"candidates": [{"source_url": rows[0]["url"] + "v2"}]}
    daily.supplement_discovery(tmp_path, tmp_path, NOW, {}, audit)
    assert audit["supplement"]["added"] == ["2612.22222"]
    assert normalize_candidate(audit["candidates"][1])["id"] == "2612.22222"
    manifest["coverage_gaps"].append("truncated")
    with pytest.raises(RuntimeError, match="检索不完整"):
        daily.supplement_discovery(tmp_path, tmp_path, NOW, {}, audit)


def test_strong_near_misses_are_searchable_and_later_admissions_remove_them(tmp_path):
    import json
    policy = {"intake_min_score": 7.6, "intake_min_quality": 7.5, "intake_min_field_fit": 7,
              "watchlist_min_fit": 6.5, "watchlist_min_quality": 8, "daily_intake_max": 1}
    papers = [scored("2612.11111", 9, 9, 9), scored("2612.22222", 8.3, 8, 6.9),
              scored("2612.33333", 9, 9, 5), scored("2612.44444", 7, 10, 10),
              scored("2612.55555", 8.5, 8.5, 8)]
    keep, rejected = gate_daily_papers(papers, {"selection_policy": policy}, now=NOW)
    assert [p["id"] for p in keep] == ["2612.11111"]
    items = daily.watchlist_candidates(papers, rejected, policy)
    assert [item["id"] for item in items] == ["2612.22222", "2612.55555"]
    assert "docs/candidates/index.json" in daily.update_watchlist(tmp_path, "20261205", items)
    assert not daily.update_watchlist(tmp_path, "20261205", items)
    (tmp_path / "docs/_sidebar.md").write_text("2612.22222v2")
    daily.update_watchlist(tmp_path, "20261206", [])
    data = json.loads((tmp_path / "docs/candidates/index.json").read_text())
    assert data["total_count"] == 1 and data["days"][0]["items"][0]["id"] == "2612.55555"


def test_historical_replay_reports_gains_and_losses_and_refuses_mixed_pools():
    import pytest
    from daily_triage import compare_shortlists
    first, second = {"id": "a"}, {"id": "b"}
    old = {"shortlist": [first], "dropped": [second]}
    new = {"shortlist": [second], "dropped": [first]}
    state = {"papers": [{"paper_id": "av2"}, {"paper_id": "b"}]}
    result = compare_shortlists(old, new, state)
    assert result["regressions"] == ["a"] and result["recovered"] == ["b"]
    new["dropped"] = [{"id": "c"}]
    with pytest.raises(ValueError, match="候选 ID"):
        compare_shortlists(old, new, state)


def test_focus_reviews_are_bounded_and_keep_base_selection():
    papers = [cand("base", "Autonomous driving world model NAVSIM closed-loop benchmark"),
              cand("wam", "What Matters in World Action Modeling", "World action models for robots"),
              cand("vla", "Fast Vision-Language-Action Policies for Robots"),
              cand("control", "Real-Time Robot Control"),
              cand("other", "Real-Time Instance Segmentation", "Applications in autonomous driving"),
              cand("radio", "VLA Astronomy")]
    profile = {"selection_policy": {"triage": {"shortlist_size": 1, "axis_review_depth": 1}}}
    report = rank_candidates(papers, profile, now=NOW)
    assert report["shortlist"][0]["id"] == "base"
    assert set(report["additional_review_ids"]) == {"wam", "vla", "control"}
    assert len(set(report["review_order"])) == len(report["shortlist"])


def test_delayed_paper_gets_review_without_bypassing_backfill_cap():
    paper = dict(cand("old", "JEPA Planning", published="2026-09-01T00:00:00Z"),
                 fetch_channels=["announcement"], announced="2026-12-03")
    report = rank_candidates([paper], {"selection_policy": {"triage": {"max_backfill_share": 0}}}, now=NOW)
    assert report["shortlist"] == []
    assert report["unmatched_leads"][0]["reason"] == "delayed_announcement"
