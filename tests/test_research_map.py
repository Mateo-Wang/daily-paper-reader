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


def test_map_retains_method_and_search_metadata(tmp_path):
    import html
    import json

    docs = tmp_path / "docs"
    folder = docs / "202612/23"
    folder.mkdir(parents=True)
    route = "202612/23/2612.12345-study"
    item = html.escape(json.dumps({"title": "Study", "evidence": "内部评分"}))
    (docs / "_sidebar.md").write_text(f'<a href="#/{route}" data-sidebar-item="{item}"></a>')
    paper = docs / (route + ".md")
    header = "---\nauthors: [Alice, Bob]\naffiliations: [Tongji]\ntitle_zh: 研究\ntldr: 使用对照实验\n"
    paper.write_text(header + "---\n")
    data = build_research_map_data(tmp_path)["papers"][0]
    assert data["mechanism"] == "使用对照实验"
    assert data["mechanism_source"] == "tldr"
    assert (data["authors"], data["affiliations"], data["title_zh"]) == ("Alice, Bob", "Tongji", "研究")
    paper.write_text(header + "transferable_mechanism: 控制变量\n---\n")
    assert build_research_map_data(tmp_path)["papers"][0]["mechanism"] == "控制变量"
    paper.unlink()
    missing = build_research_map_data(tmp_path)["papers"][0]
    assert missing["external_only"] and not missing["mechanism"]
    template = tmp_path / "docs_init" / (route + ".md")
    template.parent.mkdir(parents=True)
    template.write_text(header + "method: 模板中的方法\n---\n")
    seed = build_research_map_data(tmp_path)["papers"][0]
    assert seed["external_only"] and seed["mechanism"] == "模板中的方法"
