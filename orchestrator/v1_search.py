from __future__ import annotations
from typing import Any, Dict, List
import os
import re
import uuid
from datetime import datetime
from extractor.paper_extractor import extract_for_paper_dir
from config import AppConfig
from collector.arxiv_client import fetch_arxiv
from collector.query_builder import build_arxiv_query
from reasoning.semantic_ranker import SemanticRanker
from storage.run_store import save_json

from downloader.downloader import download_pdf
from parser.pdf_parser import pdf_bytes_to_text
from parser.text_cleaner import clean_text
from parser.section_splitter import split_sections
from storage.paper_store import ensure_dirs, save_paper

def write_meta_if_missing(paper_dir: str, meta: dict):
    path = os.path.join(paper_dir, "meta.json")
    if not os.path.exists(path):
        atomic_json_write(path, meta)


def _safe_id(s: str) -> str:
    s = (s or "").strip()
    s = re.sub(r"[^a-zA-Z0-9_\-\.]+", "_", s)
    s = s.strip("_")
    return s[:60] if s else uuid.uuid4().hex[:10]



def _paper_id_from_arxiv_id(arxiv_id: str) -> str:
    tail = (arxiv_id or "").split("/")[-1].strip()
    tail = tail.replace(".", "_")
    return _safe_id(tail)


def _paper_already_saved(papers_dir: str, paper_id: str) -> bool:
    d = os.path.join(papers_dir, paper_id)
    return os.path.exists(os.path.join(d, "paper.pdf")) and os.path.exists(os.path.join(d, "meta.json"))


def v1_search_rank_and_parse(
    cfg: AppConfig,
    query_text: str,
    wide_k: int,
    top_k: int,
    auto_parse_top_n: int,
) -> Dict[str, Any]:
    q = (query_text or "").strip()
    if not q:
        raise ValueError("Query cannot be empty.")

    ensure_dirs(
        cfg.storage.data_dir,
        cfg.storage.papers_dir,
        cfg.storage.parsed_dir,
        cfg.storage.claims_dir,
        cfg.storage.graphs_dir,
        cfg.storage.runs_dir,
    )

    arxiv_query = build_arxiv_query(q, cfg.arxiv_categories)

    raw = fetch_arxiv(
        query=arxiv_query,
        max_results=max(50, wide_k),
        timeout_sec=cfg.request_timeout_sec,
        user_agent=cfg.user_agent,
    )

    candidates: List[Dict[str, Any]] = []
    for r in raw:
        if not r.get("pdf_url"):
            continue
        candidates.append(r)

    ranker = SemanticRanker()
    ranked = ranker.rank(q, candidates, top_k=top_k)

    run_id = uuid.uuid4().hex[:10]
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    results: List[Dict[str, Any]] = []
    to_parse = min(max(0, int(auto_parse_top_n)), len(ranked))

    for idx, rp in enumerate(ranked, start=1):
        meta = rp.meta
        arxiv_id = str(meta.get("arxiv_id") or "")
        paper_id = _paper_id_from_arxiv_id(arxiv_id) if arxiv_id else _safe_id(meta.get("title", ""))

        rec = {
            "rank": idx,
            "score": rp.score,
            "paper_id": paper_id,
            "title": (meta.get("title") or "").strip(),
            "published": meta.get("published"),
            "pdf_url": meta.get("pdf_url"),
            "arxiv_id": meta.get("arxiv_id"),
            "authors": meta.get("authors", []),
            "categories": meta.get("categories", []),
            "summary": (meta.get("summary") or "").strip(),
            "parsed": False,
            "saved_dir": "",
            "parse_error": "",
            "preview_text": "",
        }

        if idx <= to_parse:
            try:
                if _paper_already_saved(cfg.storage.papers_dir, paper_id):
                    rec["parsed"] = True
                    rec["saved_dir"] = os.path.join(cfg.storage.papers_dir, paper_id)
                else:
                    pdf = download_pdf(rec["pdf_url"], cfg.request_timeout_sec, cfg.user_agent)
                    from parser.pdf_parser import pdf_bytes_to_text, pdf_bytes_to_pages
                    pages = pdf_bytes_to_pages(pdf)
                    raw_text = clean_text("\n\n".join([p["text"] for p in pages]))

                    sections = split_sections(raw_text)

                    saved = save_paper(
                        papers_dir=cfg.storage.papers_dir,
                        paper_id=paper_id,
                        meta=rec,
                        pdf_bytes=pdf,
                        raw_text=raw_text,
                        sections=sections,
                    )
                    rec["parsed"] = True
                    rec["saved_dir"] = saved["dir"]

                # Preview text for UI
                try:
                    sec_path = os.path.join(cfg.storage.papers_dir, paper_id, "sections.json")
                    if os.path.exists(sec_path):
                        import json
                        with open(sec_path, "r", encoding="utf-8") as f:
                            sections = json.load(f)
                        preview = sections.get("abstract") or sections.get("introduction") or ""
                        rec["preview_text"] = (preview or "")[:1200]
                except Exception:
                    pass

            except Exception as e:
                rec["parse_error"] = str(e)

        results.append(rec)

    out = {
        "run_id": run_id,
        "query_text": q,
        "arxiv_query": arxiv_query,
        "created_at": created_at,
        "wide_candidates": len(candidates),
        "top_k": top_k,
        "auto_parse_top_n": to_parse,
        "results": results,
    }

    save_json(f"{cfg.storage.runs_dir}/{run_id}_search.json", out)
    return out

