import json
from pathlib import Path
import pymupdf

from src.daily_fulltext import (
    extract_pdf_bytes,
    fetch_and_extract_one,
    parse_id_list,
    strip_version,
)


def _make_sample_pdf(text: str) -> bytes:
    doc = pymupdf.open()
    page = doc.new_page()
    page.insert_text((72, 72), text)
    data = doc.tobytes()
    doc.close()
    return data


def test_strip_version_and_parse_ids(tmp_path: Path):
    assert strip_version("2612.22613v2") == "2612.22613"
    f = tmp_path / "ids.json"
    f.write_text(json.dumps([{"id": "2612.17896v1"}, "2612.22613"]), encoding="utf-8")
    ids = parse_id_list("2612.22613, 2612.21380v3", f)
    assert ids == ["2612.22613", "2612.21380", "2612.17896"]


def test_extract_pdf_bytes_and_cache(tmp_path: Path):
    pdf_bytes = _make_sample_pdf("Hello World Model! Code at https://github.com/example/repo.")
    pages, full_text, code_urls = extract_pdf_bytes(pdf_bytes)
    assert pages == 1
    assert "Hello World Model!" in full_text
    assert code_urls == ["https://github.com/example/repo"]

    calls = 0

    def fake_downloader(_pid: str) -> bytes:
        nonlocal calls
        calls += 1
        return pdf_bytes

    r1 = fetch_and_extract_one(
        "2612.22613",
        tmp_path,
        meta={"title": "DriveRSI", "authors": ["Alice"]},
        downloader=fake_downloader,
    )
    assert r1["status"] == "ok"
    assert calls == 1
    saved = json.loads((tmp_path / "2612.22613.json").read_text(encoding="utf-8"))
    assert saved["title"] == "DriveRSI"
    assert saved["code_urls_found"] == ["https://github.com/example/repo"]
    # Ensure no .pdf file is ever saved to disk
    assert list(tmp_path.glob("*.pdf")) == []

    # Second call uses cache
    r2 = fetch_and_extract_one("2612.22613", tmp_path, downloader=fake_downloader)
    assert r2["status"] == "cached"
    assert calls == 1
