from __future__ import annotations
from typing import Any, Dict
import os
import json

from parser.pdf_parser import ensure_pages_json


def ensure_dirs(*dirs: str) -> None:
    for d in dirs:
        os.makedirs(d, exist_ok=True)


def save_paper(
    papers_dir: str,
    paper_id: str,
    meta: Dict[str, Any],
    pdf_bytes: bytes,
    raw_text: str,
    sections: Dict[str, Any],
) -> Dict[str, str]:
    out_dir = os.path.join(papers_dir, paper_id)
    ensure_dirs(out_dir)

    pdf_path = os.path.join(out_dir, "paper.pdf")
    with open(pdf_path, "wb") as f:
        f.write(pdf_bytes)

    meta_path = os.path.join(out_dir, "meta.json")
    with open(meta_path, "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)

    raw_path = os.path.join(out_dir, "raw.txt")
    with open(raw_path, "w", encoding="utf-8") as f:
        f.write(raw_text)

    sec_path = os.path.join(out_dir, "sections.json")
    with open(sec_path, "w", encoding="utf-8") as f:
        json.dump(sections, f, ensure_ascii=False, indent=2)

    # This guarantees pages.json exists and matches report_builder format (a list)
    ensure_pages_json(out_dir, pdf_bytes)
    pages_path = os.path.join(out_dir, "pages.json")

    return {
        "dir": out_dir,
        "pdf": pdf_path,
        "meta": meta_path,
        "raw": raw_path,
        "sections": sec_path,
        "pages": pages_path,
    }
