from pathlib import Path
from src.build_research_map import build_research_map_data


def test_build_research_map_covers_all_nine_axes_and_latest_day():
    root = Path(__file__).resolve().parents[1]
    data = build_research_map_data(root)
    assert data["total_papers"] >= 400
    assert data["latest_date"] >= "2026-12-12"
    assert len(data["axes"]) == 9
    for axis in data["axes"]:
        assert axis["title"]
        assert axis["subtitle"]
        assert axis["count"] > 0
        assert len(axis["highlights"]) > 0
    for paper in data["papers"]:
        assert paper["title"]
        assert paper["href"].startswith("#/")
        assert len(paper["axes"]) >= 1
