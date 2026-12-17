"""每日论文全文内存提取工具：固定仓库入口，供无人值守定时任务稳定放行。

设计要点：
1. 固定路径 `src/daily_fulltext.py`，避免每次在 `.local-runs/` 下临时生成新脚本导致非沙箱权限被拒。
2. 仅在内存中读取 PDF 字节流并用 PyMuPDF 提取文本，绝不向仓库或 `docs/` 保存原始 `.pdf` 或提取图片。
3. 支持按 `--ids` / `--ids-file` 批量并发抓取 arXiv 全文，自动复用已缓存结果并支持重试退避。
4. 自动从全文提取官方代码/项目链接（GitHub / GitHub Pages / Hugging Face），并合并候选元数据。

用法：
    .venv-codex/bin/python src/daily_fulltext.py \
        --ids 2612.22613,2612.17896 \
        --candidates .local-runs/gemini-daily/run_20261217/arxiv_unseen.json \
        --out-dir .local-runs/gemini-daily/run_20261217/fulltexts
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
from pathlib import Path
import re
import sys
import time
from typing import Any, Callable

import pymupdf
import requests

ARXIV_ID_RE = re.compile(r"\b(\d{4}\.\d{4,5}(?:v\d+)?)\b")
URL_RE = re.compile(r"https?://[^\s\)\]>\"'\\]+")
CODE_HOSTS = ("github.com", "github.io", "huggingface.co", "gitlab.com")
DEFAULT_USER_AGENT = "DailyPaperReader/1.0 (personal research reader)"


def strip_version(paper_id: str) -> str:
    return re.sub(r"v\d+$", "", str(paper_id or "").strip())


def parse_id_list(raw_ids: str | None = None, ids_file: Path | None = None) -> list[str]:
    found: list[str] = []
    if raw_ids:
        for token in re.split(r"[\s,]+", raw_ids.strip()):
            token = token.strip()
            if token:
                found.append(strip_version(token))
    if ids_file and ids_file.exists():
        text = ids_file.read_text(encoding="utf-8").strip()
        if text.startswith("[") or text.startswith("{"):
            data = json.loads(text)
            items = data if isinstance(data, list) else (data.get("ids") or data.get("papers") or [])
            for item in items:
                if isinstance(item, dict):
                    pid = item.get("id") or item.get("paper_id") or ""
                else:
                    pid = str(item)
                pid = strip_version(pid)
                if pid:
                    found.append(pid)
        else:
            for line in text.splitlines():
                line = line.strip()
                if line and not line.startswith("#"):
                    found.append(strip_version(line))
    # Deduplicate preserving order
    return list(dict.fromkeys(pid for pid in found if pid))


def load_candidate_metadata(candidates_path: Path | None) -> dict[str, dict[str, Any]]:
    if not candidates_path or not candidates_path.exists():
        return {}
    raw = json.loads(candidates_path.read_text(encoding="utf-8"))
    rows = raw if isinstance(raw, list) else (raw.get("papers") or raw.get("shortlist") or [])
    by_id: dict[str, dict[str, Any]] = {}
    for row in rows:
        if not isinstance(row, dict):
            continue
        pid = strip_version(row.get("id") or "")
        if pid:
            by_id[pid] = row
    return by_id


def extract_pdf_bytes(pdf_bytes: bytes, max_pages: int = 0) -> tuple[int, str, list[str]]:
    if not pdf_bytes.startswith(b"%PDF"):
        raise ValueError(f"Non-PDF response ({len(pdf_bytes)} bytes)")
    doc = pymupdf.open(stream=pdf_bytes, filetype="pdf")
    try:
        total_pages = len(doc)
        limit = total_pages if max_pages <= 0 else min(total_pages, max_pages)
        pages: list[str] = []
        for idx in range(limit):
            pages.append(f"--- PAGE {idx + 1} ---\n" + doc[idx].get_text("text"))
        full_text = "\n\n".join(pages)
    finally:
        doc.close()
    urls = sorted({u.rstrip(".,;:") for u in URL_RE.findall(full_text)})
    code_urls = [u for u in urls if any(host in u.lower() for host in CODE_HOSTS)][:20]
    return total_pages, full_text, code_urls


def download_arxiv_pdf(
    pid: str,
    *,
    timeout: tuple[int, int] = (15, 60),
    retries: int = 3,
    user_agent: str = DEFAULT_USER_AGENT,
) -> bytes:
    url = f"https://arxiv.org/pdf/{pid}"
    headers = {"User-Agent": user_agent}
    last_exc: Exception | None = None
    for attempt in range(retries):
        try:
            resp = requests.get(url, headers=headers, timeout=timeout)
            resp.raise_for_status()
            if not resp.content.startswith(b"%PDF"):
                raise ValueError(f"Non-PDF payload ({len(resp.content)} bytes) from {url}")
            return resp.content
        except Exception as exc:
            last_exc = exc
            if attempt + 1 < retries:
                time.sleep(2 * (attempt + 1))
    assert last_exc is not None
    raise last_exc


def fetch_and_extract_one(
    pid: str,
    out_dir: Path,
    *,
    meta: dict[str, Any] | None = None,
    force: bool = False,
    max_pages: int = 0,
    downloader: Callable[[str], bytes] = download_arxiv_pdf,
) -> dict[str, Any]:
    out_file = out_dir / f"{pid}.json"
    if not force and out_file.exists():
        try:
            cached = json.loads(out_file.read_text(encoding="utf-8"))
            if cached.get("status") == "ok" and int(cached.get("pages", 0)) > 0 and cached.get("text"):
                return {"id": pid, "status": "cached", "pages": cached["pages"], "chars": cached["chars"]}
        except (OSError, ValueError):
            pass

    meta = meta or {}
    try:
        pdf_bytes = downloader(pid)
        pages, full_text, code_urls = extract_pdf_bytes(pdf_bytes, max_pages=max_pages)
        record = {
            "id": pid,
            "status": "ok",
            "pages": pages,
            "chars": len(full_text),
            "title": meta.get("title", ""),
            "authors": meta.get("authors", []),
            "published": meta.get("published", ""),
            "updated": meta.get("updated", ""),
            "abstract": meta.get("abstract", ""),
            "pdf_url": f"https://arxiv.org/pdf/{pid}",
            "url": f"https://arxiv.org/abs/{pid}",
            "code_urls_found": code_urls,
            "text": full_text,
        }
        out_file.write_text(json.dumps(record, ensure_ascii=False), encoding="utf-8")
        return {"id": pid, "status": "ok", "pages": pages, "chars": len(full_text)}
    except Exception as exc:
        return {"id": pid, "status": "error", "error": str(exc)}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="In-memory arXiv PDF full-text extractor for daily reading.")
    parser.add_argument("--ids", default="", help="Comma- or whitespace-separated arXiv IDs")
    parser.add_argument("--ids-file", type=Path, default=None, help="Optional JSON or text file with arXiv IDs")
    parser.add_argument("--candidates", type=Path, default=None, help="Optional arxiv_unseen.json for metadata merge")
    parser.add_argument("--out-dir", type=Path, required=True, help="Output directory for extracted JSON files")
    parser.add_argument("--workers", type=int, default=4, help="Concurrent download workers (default: 4)")
    parser.add_argument("--max-pages", type=int, default=0, help="Optional max pages per PDF (0 = all pages)")
    parser.add_argument("--force", action="store_true", help="Re-download even if cached JSON exists")
    args = parser.parse_args(argv)

    pids = parse_id_list(args.ids, args.ids_file)
    if not pids:
        print("[FULLTEXT] No arXiv IDs provided.", file=sys.stderr)
        return 2

    args.out_dir.mkdir(parents=True, exist_ok=True)
    meta_map = load_candidate_metadata(args.candidates)

    results: list[dict[str, Any]] = []
    workers = max(1, min(args.workers, 8))
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = {
            ex.submit(
                fetch_and_extract_one,
                pid,
                args.out_dir,
                meta=meta_map.get(pid),
                force=args.force,
                max_pages=args.max_pages,
            ): pid
            for pid in pids
        }
        for fut in as_completed(futs):
            res = fut.result()
            results.append(res)
            print(json.dumps(res, ensure_ascii=False), flush=True)

    ok_count = sum(1 for r in results if r["status"] in ("ok", "cached"))
    summary = {
        "requested": len(pids),
        "ok": ok_count,
        "failed": len(pids) - ok_count,
        "results": sorted(results, key=lambda r: r["id"]),
    }
    (args.out_dir / "_manifest.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[FULLTEXT] done: {ok_count}/{len(pids)} extracted -> {args.out_dir}", flush=True)
    return 0 if ok_count > 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
