import argparse
import json
from pathlib import Path
import sys
from types import SimpleNamespace

import pytest
import requests
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import codex_daily as daily
import codex_research as research
from codex_client import CodexError
from test_codex_daily import FakeClient, paper


def raw_candidate(url="https://lab.example.org/paper", title="Memory without labels"):
    return {"title": title, "source_url": url, "pdf_url": "", "abstract": "A new memory mechanism.",
            "authors": ["A"], "published": "2026-11-27", "updated": "2026-11-27",
            "work_type": "technical_report", "discovery_urls": ["https://x.com/author/status/123"],
            "connection": "状态估计与长时记忆", "verification_basis": "原始技术报告"}


def test_reference_profile_expands_research_and_has_no_count_limit():
    profile = research.load_profile(ROOT)
    assert profile["selection_policy"]["daily_paper_limit"] is None
    assert len(profile["seed_works"]) == 80
    assert len(profile["axes"]) == 9
    assert {"x_social", "xiaohongshu", "conferences", "official_global"} <= {p["key"] for p in profile["source_lanes"]}


def test_social_is_discovery_only_and_canonicalization_keeps_openreview_id():
    with pytest.raises(ValueError, match="线索"):
        research.normalize_candidate(raw_candidate("https://www.xiaohongshu.com/explore/123"))
    assert research.canonical_url("https://openreview.net/forum?id=abc&utm_source=feed#comments") == "https://openreview.net/forum?id=abc"
    with pytest.raises(ValueError):
        research.canonical_url("http://127.0.0.1/private")


def test_cross_source_duplicates_preserve_discovery_links_and_arxiv_identity():
    primary = paper()
    primary["discovery_urls"] = [primary["url"]]
    blog = research.normalize_candidate(raw_candidate(title=primary["title"]))
    values = daily.deduplicate([blog, primary], set())
    assert len(values) == 1 and values[0]["id"] == primary["id"]
    assert "https://x.com/author/status/123" in values[0]["discovery_urls"]
    assert daily.deduplicate(values, {primary["id"]}) == []


def test_primary_metadata_beats_model_date_and_resolves_paper_pdf():
    candidate = research.normalize_candidate(raw_candidate())
    html = ('<html><head><meta name="citation_title" content="Memory without labels">'
            '<meta name="citation_author" content="Actual Author">'
            '<meta name="citation_author_institution" content="MIT CSAIL">'
            '<meta name="citation_pdf_url" content="https://arxiv.org/pdf/2611.12345v2">'
            '<meta name="citation_publication_date" content="2026/11/26"></head><body><article>'
            + 'The memory mechanism uses a recurrent state. ' * 60 + '</article></body></html>')
    response = SimpleNamespace(content=html.encode(), url=candidate["url"])
    verified = research.verify_primary(candidate, SimpleNamespace(get=lambda url: response))
    assert verified["authors"] == ["Actual Author"] and verified["published"] == "2026-11-26"
    assert verified["affiliations"] == ["MIT CSAIL"]
    assert verified["id"] == "2611.12345v2"
    assert research.article_evidence(verified, None)["level"] == "technical_article"


def test_inaccessible_primary_is_not_promoted_to_full_text():
    candidate = research.normalize_candidate(raw_candidate())
    source = SimpleNamespace(get=lambda url: (_ for _ in ()).throw(requests.ConnectionError("blocked")))
    evidence = research.article_evidence(candidate, source)
    assert evidence["level"] == "source_summary" and evidence["error"]


def test_adjacent_method_selected_for_specific_mechanism_without_keyword_gate():
    candidate = research.normalize_candidate(raw_candidate())
    candidate["primary_verified"] = True
    profile = {"axes": [{"tag": "memory_adaptation_agents"}]}
    row = {"id": candidate["id"], "research_quality": 8, "method_inspiration": 9, "field_fit": 7,
           "tags": ["memory_adaptation_agents"],
           "recommendation": "strong", "reason": "无需标注的递归状态更新可改善遮挡下状态估计",
           "role": "cross_domain_inspiration", "changed_dimension": "inference_execution",
           "transferable_mechanism": "将梯度更新的快权重与持久状态分离",
           "experiment_idea": "固定单帧图像，替换遮挡前历史并测恢复成功率", "evidence_caveat": "尚无物理实验"}
    client = SimpleNamespace(structured=lambda *args: {"papers": [row]})
    assert research.select_research(client, [candidate], profile)[0]["recommendation"] == "strong"
    row["tags"] = ["query:memory_adaptation_agents", "inference_execution"]
    assert research.select_research(client, [candidate], profile)[0]["llm_tags"] == ["query:memory_adaptation_agents"]
    row["transferable_mechanism"] = ""
    with pytest.raises(CodexError, match="机制"):
        research.select_research(client, [candidate], profile)


def test_default_agent_run_can_ingest_more_than_five(monkeypatch, tmp_path):
    renderer = daily.load_renderer(ROOT)
    monkeypatch.setattr(daily, "load_renderer", lambda root: renderer)
    monkeypatch.setattr(daily, "CodexClient", lambda *args, **kwargs: FakeClient())
    candidates = [dict(paper(f"2611.{i:05}v1"), recommendation="strong", primary_verified=True,
                       transferable_mechanism="状态更新机制", experiment_idea="同观测异历史对照") for i in range(1, 8)]
    for value in candidates:
        value.update(llm_score=9, llm_tags=["query:driving"], canonical_evidence="可检验的新机制")
    monkeypatch.setattr(daily, "research_candidates", lambda *args: ({"axes": []}, "profile-hash", candidates, None))
    monkeypatch.setattr(research, "select_research", lambda client, papers, profile: papers)
    monkeypatch.setattr(daily, "full_text", lambda *args: {"level": "full_text", "text": "正文",
        "complete_text": "正文", "error": "", "pages": 8, "total_chars": 2000, "supplied_chars": 2000})
    (tmp_path / "config.yaml").write_text("{}")
    args = argparse.Namespace(root=tmp_path, model=None, timeout=30, publish=False, branch="main",
        remote_url=daily.DEFAULT_REPO, lookback_days=3, min_score=7, max_papers=None, discovery_mode="agent")
    result = daily.run(args)
    assert result["completed_today"] == 7 and result["pending"] == 0 and result["daily_limit"] is None
    assert 'data-dpr-research-map' in (tmp_path / "docs/research/README.md").read_text()
    import json
    mapped = json.loads((tmp_path / "docs/research/map.json").read_text())
    assert mapped["total_papers"] == 7
    assert all("driving" in p["axes"] and p["mechanism"] == "状态更新机制" for p in mapped["papers"])
    again = daily.run(args)
    assert again["completed_today"] == 7


def test_social_coverage_is_not_claimed_without_tool_trace():
    class DiscoveryClient:
        last_trace = [{"event": "item.completed", "item": {"type": "web_search", "action": {"type": "search", "query": "memory research"}}}]

        def structured(self, *args, **kwargs):
            return {"research_summary": "test", "axis_coverage": [], "candidates": [], "coverage": [
                {"lane": "xiaohongshu", "status": "searched_no_hits", "queries": ["小红书 memory"], "evidence_urls": [], "limitations": ""}]}

    from datetime import datetime, timezone
    date = datetime.now(timezone.utc)
    result = research.discover(DiscoveryClient(), {"axes": [], "source_lanes": [{"key": "xiaohongshu"}]}, date, date, [])
    assert result["coverage"][0]["status"] == "not_attempted"


def test_source_audit_uses_actual_queries_instead_of_claimed_ones():
    query = "site:xiaohongshu.com 世界模型 新论文"
    result = {"coverage": [{"lane": "xiaohongshu", "status": "searched_no_hits", "queries": ["invented query"], "limitations": ""}],
              "actual_search_trace": [{"event": "item.completed", "item": {"action": {"type": "search", "queries": [query]}}}]}
    audited = research.audit_queries(result, {"axes": [], "source_lanes": [{"key": "xiaohongshu", "domains": ["xiaohongshu.com"]}]})
    assert audited["coverage"][0]["queries"] == [query]


def test_unknown_arxiv_version_is_verified_before_seen_filter():
    unversioned = paper("2611.12345")
    assert daily.deduplicate([unversioned], {"2611.12345v1"})
    verified = dict(unversioned, id="2611.12345v2", primary_verified=True)
    assert daily.deduplicate([verified], {"2611.12345v1"})
    assert not daily.deduplicate([verified], {"2611.12345v2"})


def test_fake_ip_proxy_support_does_not_allow_private_origins():
    source = research.PrimarySource.__new__(research.PrimarySource)
    source.fake_ip_dns = True
    assert source.public_resolution("198.18.0.125")
    assert source.public_resolution("::ffff:0:c612:7d")
    assert not source.public_resolution("127.0.0.1")
    assert not source.public_resolution("192.168.1.1")
    source.fake_ip_dns = False
    assert not source.public_resolution("198.18.0.125")


def test_macro_rejects_unread_sources_and_retains_research_questions(monkeypatch, tmp_path):
    renderer = daily.load_renderer(ROOT)
    monkeypatch.setattr(daily, "load_renderer", lambda root: renderer)
    monkeypatch.setattr(daily, "CodexClient", lambda *args, **kwargs: FakeClient())
    # Reuse an already validated reading note; the macro layer cannot introduce an invented source.
    candidate = dict(paper(), llm_score=9, llm_tags=["query:driving"], canonical_evidence="相关")
    from test_codex_daily import analysis
    evidence = {"level": "full_text", "text": "正文", "complete_text": "正文", "error": "", "pages": 8,
                "total_chars": 2000, "supplied_chars": 2000}
    record = daily.write_paper(renderer, tmp_path, "20261128", candidate, analysis(), evidence)
    (tmp_path / "docs/202611/28/README.md").write_text("日报")
    state = {"records": {"20261128": [record]}, "next_research_questions": {"queries": ["prior good query"]}}
    client = SimpleNamespace(structured=lambda *args: {"macro_markdown": "[invented](https://fake.example.org/paper)",
        "sources": ["https://fake.example.org/paper"], "blind_spots": [], "next_queries": []})
    research.research_digest(tmp_path, "20261128", state, {"axes": [{"tag": "driving", "question": "驾驶"}]}, client)
    text = (tmp_path / "docs/202611/28/research_digest.md").read_text()
    assert "fake.example.org" not in text
    assert state["next_research_questions"]["queries"] == ["prior good query"]


def test_quota_interruption_keeps_completed_work_and_pending_items(monkeypatch, tmp_path):
    renderer = daily.load_renderer(ROOT)
    monkeypatch.setattr(daily, "load_renderer", lambda root: renderer)
    monkeypatch.setattr(daily, "CodexClient", lambda *args, **kwargs: FakeClient())
    candidates = [dict(paper(f"2611.{i:05}v1"), recommendation="strong", llm_score=9,
                       llm_tags=["query:driving"], canonical_evidence="相关") for i in range(1, 4)]
    monkeypatch.setattr(daily, "research_candidates", lambda *args: ({"axes": []}, "hash", candidates, None))
    monkeypatch.setattr(research, "select_research", lambda client, papers, profile: papers)
    monkeypatch.setattr(daily, "full_text", lambda *args: {"level": "full_text", "text": "正文",
        "complete_text": "正文", "error": "", "pages": 8, "total_chars": 2000, "supplied_chars": 2000})
    from test_codex_daily import analysis
    calls = []

    def analyze(*args):
        calls.append(1)
        if len(calls) > 1:
            raise CodexError("quota exhausted")
        return analysis()

    monkeypatch.setattr(daily, "analyze", analyze)
    (tmp_path / "config.yaml").write_text("{}")
    args = argparse.Namespace(root=tmp_path, model=None, timeout=30, publish=False, branch="main",
        remote_url=daily.DEFAULT_REPO, lookback_days=3, min_score=7, max_papers=None, discovery_mode="agent")
    result = daily.run(args)
    assert result["completed_today"] == 1 and result["pending"] == 2
    assert "quota" in result["stopped_reason"]
    assert "分析调用中断" in (tmp_path / "docs/README.md").read_text()
