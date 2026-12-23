import json
from pathlib import Path

from src.candidates_watchlist import (
    collect_admitted_ids,
    format_day,
    merge_watchlist,
    normalize_paper_id,
    save_watchlist,
)


def test_normalize_and_format_day():
    assert format_day("20261212") == "2026-12-12"
    assert format_day("2026-12-12") == "2026-12-12"
    assert normalize_paper_id("2612.07204v2") == "2612.07204"
    assert normalize_paper_id("", "https://arxiv.org/pdf/2612.07204v1") == "2612.07204"


def test_merge_watchlist_unlimited_dedupes_and_filters_admitted():
    existing = {
        "updated_at": "2026-12-10 00:00:00 UTC",
        "days": [
            {
                "date": "2026-12-10",
                "items": [
                    {
                        "id": "2612.12668",
                        "title": "RAEM (later admitted)",
                        "summary": "旧候选",
                        "url": "https://arxiv.org/pdf/2612.12668",
                    },
                    {
                        "id": "2612.11069",
                        "title": "RoboWorld100",
                        "summary": "用多样化自由探索数据训出可评估的机器人世界模型。",
                        "url": "https://arxiv.org/pdf/2612.11069",
                    },
                ],
            }
        ],
    }
    incoming_day = [
        {
            "id": f"2612.{10000 + i}",
            "title": f"Candidate Paper {i}",
            "summary": f"把方法 {i} 引入驾驶规划，提升闭环安全性。",
            "url": f"https://arxiv.org/pdf/2612.{10000 + i}",
            "tag": "Autonomous Driving",
        }
        for i in range(40)
    ]
    merged = merge_watchlist(
        existing,
        {"20261212": incoming_day},
        admitted_ids={"2612.12668"},
        updated_at="2026-12-12 05:00:00 UTC",
    )
    assert merged["day_count"] == 2
    assert merged["total_count"] == 41  # 40 unlimited on 12-12 + 1 remaining on 12-10
    assert [d["date"] for d in merged["days"]] == ["2026-12-12", "2026-12-10"]
    all_ids = [it["id"] for d in merged["days"] for it in d["items"]]
    assert "2612.12668" not in all_ids
    assert "2612.11069" in all_ids


def test_save_watchlist_and_collect_admitted_ids(tmp_path: Path):
    docs_dir = tmp_path / "docs"
    docs_dir.mkdir(parents=True)
    (docs_dir / "_sidebar.md").write_text(
        '- <a href="#/202612/12/2612.16508-flowrdm">FlowRDM</a>\n',
        encoding="utf-8",
    )
    admitted = collect_admitted_ids(docs_dir)
    assert "2612.16508" in admitted

    data = merge_watchlist(
        None,
        {
            "2026-12-12": [
                {"id": "2612.16508", "title": "Already Admitted", "summary": "skip", "url": "https://arxiv.org/pdf/2612.16508"},
                {"id": "2612.07204", "title": "CS-WAM", "summary": "共形安全世界动作模型。", "url": "https://arxiv.org/pdf/2612.07204"},
            ]
        },
        admitted_ids=admitted,
    )
    json_path, readme_path = save_watchlist(tmp_path, data)
    assert json_path.exists()
    assert readme_path.exists()
    loaded = json.loads(json_path.read_text(encoding="utf-8"))
    assert loaded["total_count"] == 1
    assert loaded["days"][0]["items"][0]["id"] == "2612.07204"


def test_optional_search_fields_survive_watchlist_normalization():
    from src.candidates_watchlist import _normalize_item
    item = _normalize_item(dict(title="Study", id="2612.00001", authors=["Alice", "Bob"], affiliations="Tongji"))
    assert item["authors"] == "Alice, Bob" and item["affiliations"] == "Tongji"
