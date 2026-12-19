import argparse
import json
from pathlib import Path
import subprocess
import sys
from types import SimpleNamespace

import pytest
import requests
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import codex_daily as daily
from codex_client import CodexClient, CodexError, atomic_json


def paper(pid="2611.12345v1"):
    return {"id": pid, "title": "A Driving World Model " + pid.split("v")[0], "abstract": "A driving planning method.",
            "published": "2026-11-27T00:00:00Z", "updated": "2026-11-28T00:00:00Z",
            "authors": ["Researcher"], "pdf_url": f"https://arxiv.org/pdf/{pid}",
            "url": f"https://arxiv.org/abs/{pid}", "source": "arxiv", "matched_tags": ["driving"]}


def analysis():
    result = {key: "基于论文提供的证据。" for key in daily.ANALYSIS_SCHEMA["required"]}
    from paper_analysis_prompt import REQUIRED_ANALYSIS_HEADINGS
    result["detailed_markdown"] = "\n\n".join(h + "\n\n证据。" for h in REQUIRED_ANALYSIS_HEADINGS)
    result["display_tags"] = []
    result["affiliations"] = ["1SenseTime Research", "Nanyang Technological University", "SenseTime Research"]
    return result


class FakeClient:
    model = 'test'
    reasoning_effort = 'test'
    calls = 0
    cache_hits = 0

    def check_login(self):
        pass

    def structured(self, instruction, data, schema):
        self.calls += 1
        if "macro_markdown" in schema.get("properties", {}):
            return {"macro_markdown": "当前证据支持具体机制对照，跨协议结果仍需控制实验。",
                    "blind_spots": ["触觉反馈尚缺证据"], "next_queries": ["tactile policy controlled ablation"], "sources": []}
        if schema == daily.RANK_SCHEMA:
            return {"papers": [{"id": p["id"], "score": 9, "tags": ["driving"], "reason": "驾驶规划相关"}
                               for p in data["papers"]]}
        if schema == daily.ANALYSIS_SCHEMA:
            return analysis()
        return {"summary": "本日论文聚焦驾驶规划，提供新的研究线索。"}


def test_parse_real_atom_layout_and_api_error():
    feed = '''<feed xmlns="http://www.w3.org/2005/Atom" xmlns:o="http://a9.com/-/spec/opensearch/1.1/">
    <o:totalResults>1</o:totalResults><entry><id>http://arxiv.org/abs/2611.12345v2</id>
    <title>Driving\n Model</title><summary>Some abstract</summary><published>2026-11-27T00:00:00Z</published>
    <updated>2026-11-28T00:00:00Z</updated><author><name>A</name></author><category term="cs.RO"/></entry></feed>'''
    values, total = daily.parse_feed(feed)
    assert total == 1 and values[0]["id"] == "2611.12345v2"
    assert values[0]["title"] == "Driving Model"
    assert values[0]["published"] != values[0]["updated"]
    with pytest.raises(RuntimeError):
        daily.parse_feed('<feed xmlns="http://www.w3.org/2005/Atom"><entry><id>http://arxiv.org/api/errors</id><summary>bad query</summary></entry></feed>')


def test_version_dedup_does_not_reanalyze_older_papers():
    items = [paper(), paper("2611.12345v2"), paper("2611.00001v1")]
    result = daily.deduplicate(items, {"2611.12345v1", "2611.00001v2"})
    assert [p["id"] for p in result] == ["2611.12345v2"]
    assert daily.deduplicate(items, {"2611.12345v2", "2611.00001v2"}) == []


def test_rank_rejects_missing_and_hallucinated_ids():
    client = FakeClient()
    client.structured = lambda *args: {"papers": [{"id": "unknown", "score": 10, "tags": [], "reason": ""}]}
    with pytest.raises(CodexError, match="ID"):
        daily.rank_papers(client, [paper()], [{"tag": "driving", "description": "驾驶"}])


def test_pdf_failure_is_explicitly_abstract_only(tmp_path):
    source = SimpleNamespace(get=lambda *args: (_ for _ in ()).throw(requests.ConnectionError("unavailable")))
    evidence = daily.full_text(source, paper(), tmp_path)
    assert evidence["level"] == "abstract_only"
    assert evidence["text"] == paper()["abstract"] and evidence["error"]


def test_codex_uses_subscription_env_and_cached_structured_output(monkeypatch, tmp_path):
    for name in ["OPENAI_API_KEY", "CODEX_API_KEY", "DEEPSEEK_API_KEY"]:
        monkeypatch.setenv(name, "must-not-be-passed")
    monkeypatch.setattr("codex_client.shutil.which", lambda x: "/bin/codex")
    executions = []

    def fake_run(command, **kwargs):
        assert "OPENAI_API_KEY" not in kwargs["env"]
        assert "CODEX_API_KEY" not in kwargs["env"]
        if command[1] == "login":
            return SimpleNamespace(returncode=0, stdout="Logged in using ChatGPT", stderr="")
        executions.append(command)
        Path(command[command.index("--output-last-message") + 1]).write_text('{"summary":"ok"}')
        return SimpleNamespace(returncode=0, stdout="", stderr="")

    monkeypatch.setattr("codex_client.subprocess.run", fake_run)
    client = CodexClient(tmp_path)
    assert client.structured("test", {}, daily.BRIEF_SCHEMA) == {"summary": "ok"}
    assert client.structured("test", {}, daily.BRIEF_SCHEMA) == {"summary": "ok"}
    assert len(executions) == 1 and client.cache_hits == 1
    assert "--ignore-user-config" in executions[0] and "read-only" in executions[0]


def test_codex_reports_json_failure_instead_of_stderr_warning(monkeypatch, tmp_path):
    monkeypatch.setattr("codex_client.shutil.which", lambda x: "/bin/codex")

    def fake_run(command, **kwargs):
        if command[1] == "login":
            return SimpleNamespace(returncode=0, stdout="Logged in using ChatGPT", stderr="")
        return SimpleNamespace(returncode=1,
            stdout='{"type":"turn.failed","error":{"message":"service temporarily unavailable"}}\n',
            stderr="cache schema warning")

    monkeypatch.setattr("codex_client.subprocess.run", fake_run)
    with pytest.raises(CodexError, match="service temporarily unavailable"):
        CodexClient(tmp_path).structured("test", {}, daily.BRIEF_SCHEMA)
    assert list(tmp_path.glob("*.failure.json"))


def test_run_daily_cap_accumulation_and_frontend_metadata(monkeypatch, tmp_path):
    renderer = daily.load_renderer(ROOT)
    monkeypatch.setattr(daily, "load_renderer", lambda root: renderer)
    monkeypatch.setattr(daily, "CodexClient", lambda *args, **kwargs: FakeClient())
    monkeypatch.setattr(daily.ArxivSource, "search", lambda *args: [paper(), paper("2611.12346v1")])
    monkeypatch.setattr(daily, "full_text", lambda *args: {"level": "full_text", "text": "全文",
        "complete_text": "全文内容", "error": "", "pages": 10, "total_chars": 10000, "supplied_chars": 10000})
    (tmp_path / "config.yaml").write_text(yaml.safe_dump({"subscriptions": {"intent_profiles": [
        {"tag": "driving", "description": "驾驶", "keywords": [{"keyword": "autonomous driving"}]}]}}))
    args = argparse.Namespace(root=tmp_path, model=None, timeout=180, publish=False, branch="main",
        remote_url=daily.DEFAULT_REPO, lookback_days=3, min_score=7, max_papers=1)
    first = daily.run(args)
    assert first["completed_today"] == 1 and first["pending"] == 1
    second = daily.run(args)
    assert second["completed_today"] == 1  # Daily cap applies across repeated runs.
    args.max_papers = 2
    third = daily.run(args)
    assert third["completed_today"] == 2 and third["pending"] == 0
    day = third["date"]
    index = json.loads((tmp_path / "docs" / day[:6] / day[6:] / "papers.meta.json").read_text())
    assert index["count"] == 2 and index["errors"] == []
    assert (tmp_path / "docs/README.md").read_text().count('class="dpr-home-dashboard-grid"') == 1
    assert len(list((tmp_path / "docs").glob("**/2611*.md"))) == 2
    first_md = next((tmp_path / "docs").glob("**/2611*.md")).read_text()
    assert "query:driving" in first_md
    assert 'affiliations: ["SenseTime Research", "Nanyang Technological University"]' in first_md
    assert index["papers"][0]["affiliations"] == ["SenseTime Research", "Nanyang Technological University"]


def init_git(tmp_path):
    remote, root = tmp_path / "remote.git", tmp_path / "repo"
    subprocess.run(["git", "init", "--bare", str(remote)], check=True, capture_output=True)
    subprocess.run(["git", "init", "-b", "main", str(root)], check=True, capture_output=True)
    daily.git(root, "config", "user.name", "Test")
    daily.git(root, "config", "user.email", "test@example.com")
    (root / ".gitignore").write_text(".local-runs/\n")
    daily.git(root, "add", ".gitignore")
    daily.git(root, "commit", "-m", "initial")
    daily.git(root, "remote", "add", "origin", str(remote))
    daily.git(root, "push", "-u", "origin", "main")
    return root, remote


def test_git_publish_verifies_remote_and_excludes_personal_changes(tmp_path):
    root, remote = init_git(tmp_path)
    daily.git_preflight(root, "main", str(remote))
    (root / "generated.md").write_text("论文分析")
    (root / "personal.txt").write_text("private edit")
    with pytest.raises(RuntimeError, match="列表外"):
        daily.publish(root, ["generated.md"], "main", "20261128")
    (root / "personal.txt").unlink()
    sha = daily.publish(root, ["generated.md"], "main", "20261128")
    assert sha == daily.git(root, "rev-parse", "origin/main")
    assert "Co-Authored-By: xixi" in daily.git(root, "log", "-1", "--format=%B")


def test_checkpoint_resume_rejects_user_edit(tmp_path):
    root, remote = init_git(tmp_path)
    (root / "generated.md").write_text("partial result")
    daily.save_manifest(root, ["generated.md"])
    daily.git_preflight(root, "main", str(remote))
    (root / "generated.md").write_text("user changed the result")
    with pytest.raises(RuntimeError, match="断点外"):
        daily.git_preflight(root, "main", str(remote))
