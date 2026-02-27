from __future__ import annotations
from typing import Any, Dict, List
import os
import json
import uuid
from datetime import datetime

from config import AppConfig
from collector.query_builder import build_arxiv_query
from collector.arxiv_client import fetch_arxiv
from downloader.downloader import download_pdf
from parser.pdf_parser import pdf_bytes_to_text
from parser.text_cleaner import clean_text
from parser.section_splitter import split_sections
from storage.paper_store import ensure_dirs, save_paper

from ui.state import update_run, add_log


def _year_from_iso(iso: str) -> int | None:
    if not iso or len(iso) < 4:
        return None
    try:
        return int(iso[:4])
    except Exception:
        return None


def _passes_year(meta: Dict[str, Any], year_min: int, year_max: int) -> bool:
    y = _year_from_iso(str(meta.get("published", "")))
    if y is None:
        return False
    return year_min <= y <= year_max


def run_app_pipeline(cfg: AppConfig, run_id: str, topic: str) -> None:
    ensure_dirs(
        cfg.storage.data_dir,
        cfg.storage.papers_dir,
        cfg.storage.parsed_dir,
        cfg.storage.claims_dir,
        cfg.storage.graphs_dir,
        cfg.storage.runs_dir,
    )

    update_run(run_id, stage="searching", progress_now=0, progress_total=0)
    add_log(run_id, f"topic: {topic}")

    query = build_arxiv_query(topic, cfg.arxiv_categories)
    add_log(run_id, f"arXiv query: {query}")

    raw_results = fetch_arxiv(
        query=query,
        max_results=cfg.max_papers * 4,
        timeout_sec=cfg.request_timeout_sec,
        user_agent=cfg.user_agent,
    )

    picked: List[Dict[str, Any]] = []
    for r in raw_results:
        if not r.get("pdf_url"):
            continue
        if cfg.strict_source_policy and not _passes_year(r, cfg.year_min, cfg.year_max):
            continue
        picked.append(r)
        if len(picked) >= cfg.max_papers:
            break

    if not picked:
        update_run(run_id, stage="done", done=True, error="No papers matched. Try a broader topic.")
        return

    update_run(run_id, stage="downloading", progress_now=0, progress_total=len(picked))
    add_log(run_id, f"picked papers: {len(picked)}")

    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    summary: Dict[str, Any] = {
        "run_id": run_id,
        "topic": topic,
        "query": query,
        "created_at": created_at,
        "saved": [],
        "failed": [],
    }

    saved_count = 0
    for i, meta in enumerate(picked, start=1):
        title = (meta.get("title") or "").strip()
        add_log(run_id, f"downloading {i}/{len(picked)}: {title[:120]}")
        update_run(run_id, progress_now=i)

        try:
            pdf = download_pdf(meta["pdf_url"], cfg.request_timeout_sec, cfg.user_agent)

            update_run(run_id, stage="parsing")
            text = clean_text(pdf_bytes_to_text(pdf))
            sections = split_sections(text)

            paper_id = uuid.uuid4().hex[:10]
            save_paper(cfg.storage.papers_dir, paper_id, meta, pdf, text, sections)

            rec = {
                "paper_id": paper_id,
                "title": title,
                "pdf_url": meta.get("pdf_url"),
                "published": meta.get("published"),
            }
            summary["saved"].append(rec)
            saved_count += 1

            from ui.state import get_run
            rs = get_run(run_id)
            if rs:
                rs.saved.append(rec)

            add_log(run_id, f"saved paper_id={paper_id}")

        except Exception as e:
            err = {"title": title, "error": str(e)}
            summary["failed"].append(err)

            from ui.state import get_run
            rs = get_run(run_id)
            if rs:
                rs.failed.append(err)

            add_log(run_id, f"failed: {title[:80]} | {e}")

        update_run(run_id, stage="downloading")

    run_path = os.path.join(cfg.storage.runs_dir, f"{run_id}.json")
    with open(run_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    add_log(run_id, f"summary saved: {run_path}")
    update_run(run_id, stage="done", done=True, progress_now=saved_count, progress_total=saved_count)
