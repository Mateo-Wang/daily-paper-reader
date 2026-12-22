"""Tests for src/daily_fetch.py pagination, deduplication, and coverage assertions."""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import daily_fetch  # noqa: E402


def _make_feed(entries: list[tuple[str, str, str, list[str]]]) -> str:
    body = []
    for pid, title, published, cats in entries:
        cat_xml = "".join(f'<category term="{c}" />' for c in cats)
        body.append(
            f"""<entry>
  <id>http://arxiv.org/abs/{pid}v1</id>
  <title>{title}</title>
  <summary>Abstract for {title}</summary>
  <published>{published}</published>
  <updated>{published}</updated>
  <author><name>Author A</name></author>
  {cat_xml}
</entry>"""
        )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<feed xmlns="http://www.w3.org/2005/Atom">'
        + "\n".join(body)
        + "</feed>"
    )


def _listing(date, *ids):
    rows = "".join(f'<dt><a href="/abs/{pid}">arXiv:{pid}</a></dt><dd>Title</dd>' for pid in ids)
    return (f'<div>Total of {len(ids)} entries</div><dl id="articles">'
            f'<h3>{date} (showing {len(ids)} of {len(ids)} entries )</h3>{rows}</dl>')


def test_fetch_arxiv_window_paginates_until_cutoff():
    calls: list[str] = []

    def fake_fetcher(url: str) -> str:
        calls.append(url)
        if "start=0" in url:
            return _make_feed(
                [
                    ("2612.15000", "Recent Paper 1", "2026-12-10T10:00:00Z", ["cs.CV"]),
                    ("2612.14000", "Recent Paper 2", "2026-12-09T10:00:00Z", ["cs.CV"]),
                ]
            )
        return _make_feed(
            [
                ("2612.11222", "Seoul Drive Model", "2026-12-07T14:49:11Z", ["cs.CV"]),
                ("2612.00100", "Too Old Paper", "2026-12-01T10:00:00Z", ["cs.CV"]),
            ]
        )

    cutoff = datetime(2026, 12, 4, 0, 0, tzinfo=timezone.utc)
    items, stats = daily_fetch.fetch_arxiv_window(
        "cat:cs.CV", cutoff, page_size=2, max_items=10, sleep_sec=0, fetcher=fake_fetcher
    )
    ids = [p["id"] for p in items]
    assert len(calls) == 2
    assert stats["reached_cutoff"] is True
    assert "2612.11222" in ids
    assert "2612.00100" not in ids


def test_run_fetch_dedups_merges_hf_and_flags_gaps(tmp_path: Path):
    state_path = tmp_path / "state.json"
    state_path.write_text(json.dumps({"seen": ["2612.15000v1"]}), encoding="utf-8")
    docs_dir = tmp_path / "docs"
    docs_dir.mkdir()

    def fake_fetcher(url: str) -> str:
        if "/pastweek" in url:
            return _listing("Thu, 10 Dec 2026", "2612.14000")
        if "huggingface.co" in url:
            return json.dumps([{"paper": {"id": "2612.11222", "title": "Seoul Drive Model", "upvotes": 42}}])
        if "id_list=" in url:
            return _make_feed([("2612.11222", "Seoul Drive Model", "2026-12-07T14:49:11Z", ["cs.CV"])])
        return _make_feed(
            [
                ("2612.15000", "Already Seen", "2026-12-10T10:00:00Z", ["cs.CV"]),
                ("2612.14000", "Unseen Paper", "2026-12-09T10:00:00Z", ["cs.CV"]),
            ]
        )

    out_dir = tmp_path / "run"
    manifest = daily_fetch.run_fetch(
        day_str="20261211",
        out_dir=out_dir,
        categories=("cs.CV",),
        lookback_days=7,
        hf_days=2,
        enable_community_feeds=False,
        page_size=50,
        state_path=state_path,
        docs_dir=docs_dir,
        fetcher=fake_fetcher,
        sleep_sec=0,
    )
    unseen = json.loads((out_dir / "arxiv_unseen.json").read_text(encoding="utf-8"))
    ids = {p["id"] for p in unseen}
    assert "2612.15000" not in ids  # deduped from state.json
    assert "2612.14000" in ids
    assert "2612.11222" in ids  # backfilled via HF -> id_list!
    assert manifest["complete"] is True
    assert "cs.CL" in daily_fetch.DEFAULT_CATEGORIES
    assert len(daily_fetch.DEFAULT_TARGETED_QUERIES) >= 7
    assert "updated" in manifest["channels"]


def test_fetch_arxiv_window_supports_last_updated_sort():
    seen_urls: list[str] = []

    def fake_fetcher(url: str) -> str:
        seen_urls.append(url)
        return (
            '<?xml version="1.0" encoding="UTF-8"?>'
            '<feed xmlns="http://www.w3.org/2005/Atom">'
            '<entry>'
            '<id>http://arxiv.org/abs/2609.00123v2</id>'
            '<title>Major v2 Driving World Model Update</title>'
            '<summary>Now with full code release and closed-loop NAVSIM eval.</summary>'
            '<published>2026-09-01T00:00:00Z</published>'
            '<updated>2026-12-10T12:00:00Z</updated>'
            '<author><name>Author B</name></author>'
            '<category term="cs.CV" />'
            '</entry>'
            '</feed>'
        )

    cutoff = datetime(2026, 12, 8, 0, 0, tzinfo=timezone.utc)
    items, stats = daily_fetch.fetch_arxiv_window(
        'all:"driving world"', cutoff, sort_by="lastUpdatedDate", page_size=50, sleep_sec=0, fetcher=fake_fetcher
    )
    assert any("sortBy=lastUpdatedDate" in u for u in seen_urls)
    assert stats["sort_by"] == "lastUpdatedDate"
    assert [p["id"] for p in items] == ["2609.00123"]


def test_run_fetch_merges_and_tags_x_ids(tmp_path: Path):
    state_path = tmp_path / "state.json"
    state_path.write_text(json.dumps({"seen": []}), encoding="utf-8")
    docs_dir = tmp_path / "docs"
    docs_dir.mkdir()
    x_ids_path = tmp_path / "x_ids.json"
    x_ids_path.write_text(json.dumps(["2612.88888v1"]), encoding="utf-8")

    def fake_fetcher(url: str) -> str:
        if "/pastweek" in url:
            return _listing("Thu, 10 Dec 2026", "2612.14000")
        if "huggingface.co" in url:
            return "[]"
        if "id_list=" in url:
            return _make_feed([("2612.88888", "X Discovered World Model", "2026-12-10T10:00:00Z", ["cs.CV"])])
        return _make_feed([("2612.14000", "Regular Paper", "2026-12-09T10:00:00Z", ["cs.CV"])])

    out_dir = tmp_path / "run"
    manifest = daily_fetch.run_fetch(
        day_str="20261211",
        out_dir=out_dir,
        categories=("cs.CV",),
        lookback_days=7,
        updated_lookback_days=0,
        hf_days=1,
        page_size=50,
        x_ids_path=x_ids_path,
        enable_community_feeds=False,
        state_path=state_path,
        docs_dir=docs_dir,
        fetcher=fake_fetcher,
        sleep_sec=0,
    )
    unseen = {p["id"]: p for p in json.loads((out_dir / "arxiv_unseen.json").read_text(encoding="utf-8"))}
    assert "2612.88888" in unseen
    assert "x_social" in unseen["2612.88888"]["fetch_channels"]
    assert manifest["x_ids_count"] == 1


def test_community_awesome_and_lab_rss_feeds_backfill_recent_papers(tmp_path: Path):
    state_path = tmp_path / "state.json"
    state_path.write_text(json.dumps({"seen": []}), encoding="utf-8")
    docs_dir = tmp_path / "docs"
    docs_dir.mkdir()

    rss_xml = """<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel><title>Lab Blog</title>
  <item>
    <title>New Driving Foundation Model</title>
    <link>https://deepmind.google/blog/new-driving-model</link>
    <pubDate>Thu, 10 Dec 2026 12:00:00 GMT</pubDate>
    <description>Read our paper at https://arxiv.org/abs/2612.77001v1</description>
  </item>
  <item>
    <title>Old Blog Post</title>
    <link>https://deepmind.google/blog/old-post</link>
    <pubDate>Thu, 01 Oct 2026 12:00:00 GMT</pubDate>
    <description>Old paper https://arxiv.org/abs/2610.00001</description>
  </item>
</channel></rss>"""

    def fake_fetcher(url: str) -> str:
        if "/pastweek" in url:
            return _listing("Thu, 10 Dec 2026", "2612.14000")
        if "huggingface.co" in url:
            if "sort=trending" in url:
                return json.dumps([{"paper": {"id": "2612.77002", "title": "Trending Paper", "upvotes": 99}}])
            return "[]"
        if "raw.githubusercontent.com" in url:
            return "- [New WAM](https://arxiv.org/abs/2612.77003)\n- [Very Old](https://arxiv.org/abs/2401.00001)\n"
        if "rss" in url or "feed" in url:
            return rss_xml
        if "id_list=" in url:
            return _make_feed([
                ("2612.77001", "Lab RSS Paper", "2026-12-10T10:00:00Z", ["cs.CV"]),
                ("2612.77002", "HF Trending Paper", "2026-12-09T10:00:00Z", ["cs.RO"]),
                ("2612.77003", "Awesome World Model Paper", "2026-12-08T10:00:00Z", ["cs.CV"]),
            ])
        return _make_feed([("2612.14000", "Regular Paper", "2026-12-09T10:00:00Z", ["cs.CV"])])

    out_dir = tmp_path / "run"
    manifest = daily_fetch.run_fetch(
        day_str="20261211",
        out_dir=out_dir,
        categories=("cs.CV",),
        lookback_days=7,
        updated_lookback_days=0,
        hf_days=1,
        lab_rss_days=7,
        enable_community_feeds=True,
        page_size=50,
        state_path=state_path,
        docs_dir=docs_dir,
        fetcher=fake_fetcher,
        sleep_sec=0,
    )
    unseen = {p["id"]: p for p in json.loads((out_dir / "arxiv_unseen.json").read_text(encoding="utf-8"))}
    lab_feeds = json.loads((out_dir / "lab_feeds.json").read_text(encoding="utf-8"))
    assert "2612.77001" in unseen and "lab_rss" in unseen["2612.77001"]["fetch_channels"]
    assert "2612.77002" in unseen  # HF trending
    assert "2612.77003" in unseen and "awesome_feed" in unseen["2612.77003"]["fetch_channels"]
    assert "2401.00001" not in unseen  # old awesome ID filtered out by recent prefix
    assert any(p["title"] == "New Driving Foundation Model" for p in lab_feeds)
    assert not any(p["title"] == "Old Blog Post" for p in lab_feeds)
    assert manifest["lab_rss_posts_count"] >= 1
    assert manifest["awesome_recent_count"] >= 1

def test_pagination_uses_total_for_short_pages_and_flags_repeated_pages():
    calls = []
    def fetch(url):
        calls.append(url)
        pid = "2612.10001" if len(calls) == 1 else "2612.10002"
        return _make_feed([(pid, "Recent", "2026-12-03T00:00:00Z", [])]).replace(
            "</feed>", "<totalResults>3</totalResults></feed>")

    rows, status = daily_fetch.fetch_arxiv_window(
        "cat:cs.RO", datetime(2026, 12, 1, tzinfo=timezone.utc),
        page_size=2, max_items=3, fetcher=fetch, sleep_sec=0)
    assert len(rows) == 2 and not status["reached_cutoff"]
    assert "start=1" in calls[1] and "max_results=1" in calls[2]
    assert "repeated page" in status["errors"][0]


def test_retry_only_missing_external_ids_and_report_invalid_input():
    calls = []
    def fetch(url):
        calls.append(url)
        return _make_feed([("2612.10001", "Found", "2026-12-03T00:00:00Z", [])])

    rows, errors = daily_fetch.fetch_arxiv_by_ids(
        ["2612.10001v2", "2612.10002", "bad"], fetcher=fetch, sleep_sec=0)
    assert len(rows) == 1
    assert len(calls) == 2 and "2612.10001" not in calls[1]
    assert "bad" in str(errors) and "2612.10002" in str(errors)


def test_versions_are_audited_without_duplicate_admission(tmp_path):
    state = tmp_path / "state.json"
    state.write_text('{"seen": ["2612.10001v1"]}')
    def fetch(url):
        if "/pastweek" in url:
            return _listing("Wed, 02 Dec 2026", "2612.10001")
        if "huggingface.co" in url:
            return "[]"
        return _make_feed([("2612.10001", "A revision", "2026-12-01T00:00:00Z", [])]).replace(
            "10001v1", "10001v2").replace("<updated>2026-12-01", "<updated>2026-12-03")

    manifest = daily_fetch.run_fetch(day_str="20261203", out_dir=tmp_path, state_path=state,
                                     docs_dir=tmp_path, enable_community_feeds=False,
                                     fetcher=fetch, sleep_sec=0)
    assert manifest["complete"] and manifest["unseen_candidates"] == 0
    assert manifest["revision_leads"] == 1
    assert json.loads((tmp_path / "revisions.json").read_text())[0]["versioned_id"] == "2612.10001v2"


def test_delayed_announcements_are_deduplicated_and_retried(tmp_path):
    calls = []

    def fetch(url):
        if "/pastweek" in url:
            return _listing("Fri, 18 Dec 2026", "2612.11111", "2612.22222", "2612.33333")
        if "huggingface.co" in url:
            return "[]"
        if "id_list" in url:
            calls.append(url)
            if len(calls) == 1:
                raise daily_fetch.ArxivRateLimited("429")
            return _make_feed([("2612.33333", "JEPA planning", "2026-10-28T01:00:00Z", ["cs.RO"])])
        return _make_feed([("2612.22222", "Robot", "2026-12-17T00:00:00Z", ["cs.RO"])])

    def run(day):
        folder = tmp_path / f"run_{day}"
        return daily_fetch.run_fetch(day_str=day, out_dir=folder, state_path=tmp_path / "state.json",
                                     docs_dir=tmp_path, categories=("cs.RO", "cs.CV"),
                                     fetcher=fetch, sleep_sec=0, enable_community_feeds=False)

    (tmp_path / "state.json").write_text('{"seen":["2612.11111v1"]}')
    first = run("20261220")
    assert not first["complete"] and first["pending_recheck"]["ids"] == ["2612.33333"]
    assert first["channels"]["backfill_ids"]["requested"] == 1 and len(calls) == 1
    second = run("20261221")
    assert second["complete"] and not second["pending_recheck"]["ids"]
    rows = json.loads((tmp_path / "run_20261221/arxiv_unseen.json").read_text())
    assert len(rows) == 2
    delayed = next(row for row in rows if row["id"] == "2612.33333")
    assert delayed["published"].startswith("2026-10-28") and delayed["announced"] == "2026-12-18"
    assert {"announcement", "retry"} <= set(delayed["fetch_channels"])


def test_retry_failed_query_keeps_original_cutoff_and_clears_on_success(tmp_path):
    def run(day, blocked):
        def fetch(url):
            if "huggingface.co" in url:
                return "[]"
            if "sortBy=lastUpdatedDate" in url and blocked:
                raise daily_fetch.ArxivRateLimited("HTTP 429")
            return _make_feed([])

        return daily_fetch.run_fetch(day_str=day, out_dir=tmp_path / f"run_{day}",
                                     state_path=tmp_path / "state.json", docs_dir=tmp_path,
                                     categories=(), enable_community_feeds=False, fetcher=fetch, sleep_sec=0)

    first = run("20261220", True)
    assert set(first["pending_recheck"]["windows"]) == {"updated:driving_updated", "updated:wam_vla_updated"}
    second = run("20261221", True)
    # The retry was rate-limited again, so subsequent channels were deferred one day.
    assert second["pending_recheck"]["windows"]["updated:driving_updated"] == "20261220"
    assert second["pending_recheck"]["windows"]["targeted:driving_core"] == "20261221"
    recovered = run("20261222", False)
    assert recovered["channels"]["updated"]["driving_updated"]["cutoff_utc"].startswith("2026-12-17")
    assert recovered["channels"]["targeted"]["driving_core"]["cutoff_utc"].startswith("2026-12-07")
    assert recovered["complete"] and not recovered["pending_recheck"]["windows"]


def test_audit_without_local_manifest_restores_unresolved_ids(tmp_path):
    (tmp_path / "audit_20261221.json").write_text(json.dumps({
        "day": "20261221", "coverage_gaps": ["targeted query driving_core errors: 429",
            "external id_list backfill errors: ['Unresolved IDs: 2612.12345. 429']"]}))
    result = daily_fetch.previous_gaps(tmp_path / "run_20261222", datetime(2026, 12, 22), tmp_path)
    assert result == {"windows": {"targeted:driving_core": "20261221"}, "ids": ["2612.12345"]}


def test_api_rate_limit_defers_remaining_requests_but_keeps_public_feeds(tmp_path, monkeypatch):
    api_calls = []

    def curl(command, **kwargs):
        url = command[-1]
        if "huggingface.co" in url:
            return daily_fetch.subprocess.CompletedProcess(command, 0, b"[]", b"")
        api_calls.append(url)
        return daily_fetch.subprocess.CompletedProcess(command, 22, b"", b"curl: (22) returned error: 429")

    monkeypatch.setattr(daily_fetch.subprocess, "run", curl)
    monkeypatch.setattr(daily_fetch, "_last_api_request", 0)
    result = daily_fetch.run_fetch(day_str="20261221", out_dir=tmp_path, categories=("cs.AI",),
                                   state_path=tmp_path / "state.json", docs_dir=tmp_path,
                                   enable_community_feeds=False, sleep_sec=0)
    assert len(api_calls) == 1
    assert not result["complete"] and len(result["channels"]["hf_daily"]["dates_ok"]) == 5
    assert "cat:cs.AI" in result["pending_recheck"]["windows"]
    assert "updated:wam_vla_updated" in result["pending_recheck"]["windows"]


def test_announcement_with_missing_rows_is_not_reported_as_complete(tmp_path):
    def fetch(url):
        if "/pastweek" in url:
            return _listing("Fri, 18 Dec 2026", "2612.12345").replace("Total of 1", "Total of 2")
        return "[]" if "huggingface.co" in url else _make_feed([])

    result = daily_fetch.run_fetch(day_str="20261220", out_dir=tmp_path, categories=("cs.RO",),
                                   state_path=tmp_path / "state.json", docs_dir=tmp_path,
                                   enable_community_feeds=False, sleep_sec=0, fetcher=fetch)
    assert not result["complete"]
    assert "announcement cs.RO incomplete" in result["coverage_gaps"][0]
