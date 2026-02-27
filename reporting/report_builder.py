from __future__ import annotations
from typing import Any, Dict, List, Tuple, Callable, Optional
import os
import json
import re
import time

from reporting.templates import KID_OUTLINE, EXPERT_OUTLINE, CRITIQUE_OUTLINE, FUTURE_IMPACT_OUTLINE, SYSTEM_RULES, KID_GUIDELINES, EXPERT_GUIDELINES, CRITIQUE_GUIDELINES, FUTURE_IMPACT_GUIDELINES
from storage.report_store import report_paths, save_text, append_text
from extractor.llm_runner import llm_generate_text


ProgressCb = Callable[[Dict[str, Any]], None]

def _load_json(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def _load_pages(pages_path: str) -> List[Dict[str, Any]]:
    with open(pages_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, dict):
        data = data.get("pages", [])
    if not isinstance(data, list):
        return []
    return data

def _clip(s: str, n: int) -> str:
    s = (s or "").strip()
    s = re.sub(r"\s+", " ", s)
    return s[:n]

def _pick_pages(pages: List[Dict[str, Any]], mode: str, max_pages: int = 10) -> List[Dict[str, Any]]:
    keywords = {
        "kid": ["abstract", "introduction", "overview", "figure", "example", "we show"],
        "expert": ["method", "methods", "experiment", "simulation", "results", "discussion", "uncertainty", "error"],
        "summary": ["abstract", "introduction", "results", "conclusion", "we show", "we find"],
    }.get(mode, ["abstract", "introduction", "results"])

    scored: List[Tuple[int, Dict[str, Any]]] = []
    for p in pages:
        text = (p.get("text") or "")
        low = text.lower()
        score = 0
        for k in keywords:
            score += low.count(k)
        scored.append((score, p))

    scored.sort(key=lambda x: x[0], reverse=True)
    chosen = [p for s, p in scored if (p.get("text") or "").strip()][:max_pages]

    if pages:
        first = pages[0]
        if first not in chosen and (first.get("text") or "").strip():
            chosen = [first] + chosen

    return chosen[:max_pages]

def _evidence_pack(pages: List[Dict[str, Any]], max_chars: int = 6500) -> str:
    blocks: List[str] = []
    used = 0
    for p in pages:
        pg = p.get("page_number", p.get("page_index", 0) + 1)
        t = _clip(p.get("text") or "", 1800)
        block = f"[PAGE {pg}] {t}\n\n"
        if used + len(block) > max_chars:
            break
        blocks.append(block)
        used += len(block)
    return "".join(blocks).strip()

def _read_checkpoint(path: str) -> Dict[str, Any]:
    if not os.path.exists(path):
        return {
            "summary_done": False,
            "kid_done_chapters": [],
            "expert_done_chapters": [],
            "updated_at": None,
            "errors": {},
        }
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {
            "summary_done": False,
            "kid_done_chapters": [],
            "expert_done_chapters": [],
            "updated_at": None,
            "errors": {"checkpoint": "corrupt"},
        }

def _write_checkpoint(path: str, ck: Dict[str, Any]) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(ck, f, ensure_ascii=False, indent=2)

def _log(paths: Dict[str, str], line: str) -> None:
    ts = time.strftime("%Y-%m-%d %H:%M:%S")
    append_text(paths["log"], f"[{ts}] {line}\n")

def _notify(cb: Optional[ProgressCb], payload: Dict[str, Any]) -> None:
    if cb:
        cb(payload)

def _chapter_prompt(
    title: str,
    mode: str,
    chapter: str,
    assistant: Dict[str, Any],
    evidence_text: str,
    target_words: int,
) -> str:
    one_line = assistant.get("one_line", "")
    problem = assistant.get("problem", "")
    method = assistant.get("method", "")
    results = assistant.get("key_results", "")
    limitations = assistant.get("limitations", "")
    missing = assistant.get("missing_info", []) or []
    missing_text = "\n".join([f"- {x}" for x in missing]) if missing else "None detected."
    
    # Get mode-specific guidelines
    mode_guidelines = {
        "kid": KID_GUIDELINES,
        "expert": EXPERT_GUIDELINES,
        "critique": CRITIQUE_GUIDELINES,
        "future_impact": FUTURE_IMPACT_GUIDELINES,
    }.get(mode, "")

    return f"""
{SYSTEM_RULES}

{mode_guidelines}

Paper title: {title}

Mode: {mode}
Chapter: {chapter}

Baseline facts from assistant.json:
One-line: {one_line}
Problem: {problem}
Method: {method}
Key results: {results}
Limitations: {limitations}

Known missing signals:
{missing_text}

Rules:
Use ONLY the evidence below.
If something is not supported, write: Not stated in the paper.
Be detailed and step-by-step.
Avoid fluff.

Write this chapter so the full report can reach about {target_words} words.

Evidence:
{evidence_text}
""".strip()

def _write_header_if_new(path: str, title: str, mode: str) -> None:
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return
    save_text(path, f"# {title}\n\nMode: {mode}\n\n")

def build_reports_for_paper_dir(
    paper_dir: str,
    llm_cfg: Dict[str, Any],
    assistant_cfg: Dict[str, Any],
    run_mode: str = "preview",  # preview | summary | full
    progress_cb: Optional[ProgressCb] = None,
) -> Dict[str, str]:
    paths = report_paths(paper_dir)

    meta_path = os.path.join(paper_dir, "meta.json")
    pages_path = os.path.join(paper_dir, "pages.json")
    assistant_path = os.path.join(paper_dir, "assistant.json")

    if not os.path.exists(meta_path) or not os.path.exists(pages_path) or not os.path.exists(assistant_path):
        raise FileNotFoundError("paper_dir must contain meta.json, pages.json, assistant.json")

    meta = _load_json(meta_path)
    pages = _load_pages(pages_path)
    assistant = _load_json(assistant_path)

    title = (assistant.get("paper_title") or meta.get("title") or "Untitled").strip()

    ck = _read_checkpoint(paths["checkpoint"])

    llm_enabled = bool(llm_cfg.get("enabled", False))
    if not llm_enabled:
        raise RuntimeError("LLM is disabled. Turn it on for local generation.")

    _notify(progress_cb, {"stage": "start", "paper_dir": paper_dir, "mode": run_mode})
    _log(paths, f"start mode={run_mode}")

    # preview mode generates only the summary report
    if run_mode == "preview":
        run_mode = "summary"

    # SUMMARY REPORT (4–5 pages)
    if run_mode in ("summary", "full") and not ck.get("summary_done", False):
        _notify(progress_cb, {"stage": "summary", "status": "running"})
        _log(paths, "summary start")

        summary_pages = _pick_pages(pages, "summary", max_pages=6)
        summary_evidence = _evidence_pack(summary_pages, max_chars=7000)

        # target words for 4–5 pages
        summary_target = int(assistant_cfg.get("summary_target_words", 2600))

        summary_outline = [
            "Assistant summary (expanded)",
            "Problem explained",
            "Method explained",
            "Key results explained",
            "Limitations and missing info",
            "What the paper claims vs what is unclear",
        ]

        _write_header_if_new(paths["summary"], title, "summary")

        for i, chap in enumerate(summary_outline, start=1):
            _notify(progress_cb, {"stage": "summary", "chapter": chap, "i": i, "n": len(summary_outline)})
            t0 = time.time()

            prompt = _chapter_prompt(title, "summary", chap, assistant, summary_evidence, summary_target)

            try:
                text = llm_generate_text(llm_cfg, prompt).strip()
                if not text:
                    text = "Not stated in the paper."
                append_text(paths["summary"], f"## {chap}\n\n{text}\n\n")
                _log(paths, f"summary chapter ok: {chap} sec={round(time.time()-t0,1)}")
            except Exception as e:
                ck.setdefault("errors", {})["summary"] = str(e)
                _write_checkpoint(paths["checkpoint"], ck)
                _log(paths, f"summary chapter fail: {chap} err={e}")
                raise

        ck["summary_done"] = True
        ck["updated_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        _write_checkpoint(paths["checkpoint"], ck)
        _notify(progress_cb, {"stage": "summary", "status": "done"})
        _log(paths, "summary done")

    # If user only wanted summary, stop here
    if run_mode == "summary":
        _notify(progress_cb, {"stage": "done", "mode": "summary"})
        _log(paths, "done summary")
        return paths

    # FULL REPORTS (kid + expert)
    kid_target = int(assistant_cfg.get("kid_mode_target_words", 18000))
    expert_target = int(assistant_cfg.get("expert_mode_target_words", 14000))

    kid_pages = _pick_pages(pages, "kid", max_pages=10)
    expert_pages = _pick_pages(pages, "expert", max_pages=10)

    evidence = {
        "kid_pages": [p.get("page_number") for p in kid_pages],
        "expert_pages": [p.get("page_number") for p in expert_pages],
    }
    with open(paths["evidence"], "w", encoding="utf-8") as f:
        json.dump(evidence, f, ensure_ascii=False, indent=2)

    kid_done = set(ck.get("kid_done_chapters", []) or [])
    expert_done = set(ck.get("expert_done_chapters", []) or [])

    _write_header_if_new(paths["kid"], title, "kid")
    _write_header_if_new(paths["expert"], title, "expert")

    # Generate kid chapters
    _notify(progress_cb, {"stage": "kid", "status": "running"})
    for idx, chap in enumerate(KID_OUTLINE, start=1):
        if chap in kid_done:
            _notify(progress_cb, {"stage": "kid", "chapter": chap, "skipped": True, "i": idx, "n": len(KID_OUTLINE)})
            continue

        # small per chapter evidence, not full bundle
        chap_pages = _pick_pages(kid_pages, "kid", max_pages=3)
        chap_evidence = _evidence_pack(chap_pages, max_chars=6500)

        _notify(progress_cb, {"stage": "kid", "chapter": chap, "i": idx, "n": len(KID_OUTLINE)})
        t0 = time.time()
        prompt = _chapter_prompt(title, "kid", chap, assistant, chap_evidence, kid_target)

        try:
            text = llm_generate_text(llm_cfg, prompt).strip()
            if not text:
                text = "Not stated in the paper."
            append_text(paths["kid"], f"## {chap}\n\n{text}\n\n")

            ck.setdefault("kid_done_chapters", []).append(chap)
            ck["updated_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            _write_checkpoint(paths["checkpoint"], ck)

            _log(paths, f"kid chapter ok: {chap} sec={round(time.time()-t0,1)}")
        except Exception as e:
            ck.setdefault("errors", {})[f"kid::{chap}"] = str(e)
            _write_checkpoint(paths["checkpoint"], ck)
            _log(paths, f"kid chapter fail: {chap} err={e}")
            raise

    _notify(progress_cb, {"stage": "kid", "status": "done"})

    # Generate expert chapters
    _notify(progress_cb, {"stage": "expert", "status": "running"})
    for idx, chap in enumerate(EXPERT_OUTLINE, start=1):
        if chap in expert_done:
            _notify(progress_cb, {"stage": "expert", "chapter": chap, "skipped": True, "i": idx, "n": len(EXPERT_OUTLINE)})
            continue

        chap_pages = _pick_pages(expert_pages, "expert", max_pages=3)
        chap_evidence = _evidence_pack(chap_pages, max_chars=6500)

        _notify(progress_cb, {"stage": "expert", "chapter": chap, "i": idx, "n": len(EXPERT_OUTLINE)})
        t0 = time.time()
        prompt = _chapter_prompt(title, "expert", chap, assistant, chap_evidence, expert_target)

        try:
            text = llm_generate_text(llm_cfg, prompt).strip()
            if not text:
                text = "Not stated in the paper."
            append_text(paths["expert"], f"## {chap}\n\n{text}\n\n")

            ck.setdefault("expert_done_chapters", []).append(chap)
            ck["updated_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            _write_checkpoint(paths["checkpoint"], ck)

            _log(paths, f"expert chapter ok: {chap} sec={round(time.time()-t0,1)}")
        except Exception as e:
            ck.setdefault("errors", {})[f"expert::{chap}"] = str(e)
            _write_checkpoint(paths["checkpoint"], ck)
            _log(paths, f"expert chapter fail: {chap} err={e}")
            raise

    _notify(progress_cb, {"stage": "expert", "status": "done"})
    
    # Generate critique chapters
    critique_target = int(assistant_cfg.get("critique_mode_target_words", 12000))
    critique_pages = _pick_pages(pages, "expert", max_pages=12)
    
    critique_done = set(ck.get("critique_done_chapters", []) or [])
    _write_header_if_new(paths["critique"], title, "critique")
    
    _notify(progress_cb, {"stage": "critique", "status": "running"})
    for idx, chap in enumerate(CRITIQUE_OUTLINE, start=1):
        if chap in critique_done:
            _notify(progress_cb, {"stage": "critique", "chapter": chap, "skipped": True, "i": idx, "n": len(CRITIQUE_OUTLINE)})
            continue
        
        chap_pages = _pick_pages(critique_pages, "expert", max_pages=4)
        chap_evidence = _evidence_pack(chap_pages, max_chars=7000)
        
        _notify(progress_cb, {"stage": "critique", "chapter": chap, "i": idx, "n": len(CRITIQUE_OUTLINE)})
        t0 = time.time()
        prompt = _chapter_prompt(title, "critique", chap, assistant, chap_evidence, critique_target)
        
        try:
            text = llm_generate_text(llm_cfg, prompt).strip()
            if not text:
                text = "Not stated in the paper."
            append_text(paths["critique"], f"## {chap}\n\n{text}\n\n")
            
            ck.setdefault("critique_done_chapters", []).append(chap)
            ck["updated_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            _write_checkpoint(paths["checkpoint"], ck)
            
            _log(paths, f"critique chapter ok: {chap} sec={round(time.time()-t0,1)}")
        except Exception as e:
            ck.setdefault("errors", {})[f"critique::{chap}"] = str(e)
            _write_checkpoint(paths["checkpoint"], ck)
            _log(paths, f"critique chapter fail: {chap} err={e}")
            raise
    
    _notify(progress_cb, {"stage": "critique", "status": "done"})
    
    # Generate future impact chapters
    future_target = int(assistant_cfg.get("future_impact_target_words", 8000))
    future_pages = _pick_pages(pages, "summary", max_pages=8)
    
    future_done = set(ck.get("future_impact_done_chapters", []) or [])
    _write_header_if_new(paths["future_impact"], title, "future_impact")
    
    _notify(progress_cb, {"stage": "future_impact", "status": "running"})
    for idx, chap in enumerate(FUTURE_IMPACT_OUTLINE, start=1):
        if chap in future_done:
            _notify(progress_cb, {"stage": "future_impact", "chapter": chap, "skipped": True, "i": idx, "n": len(FUTURE_IMPACT_OUTLINE)})
            continue
        
        chap_pages = _pick_pages(future_pages, "summary", max_pages=3)
        chap_evidence = _evidence_pack(chap_pages, max_chars=5000)
        
        _notify(progress_cb, {"stage": "future_impact", "chapter": chap, "i": idx, "n": len(FUTURE_IMPACT_OUTLINE)})
        t0 = time.time()
        prompt = _chapter_prompt(title, "future_impact", chap, assistant, chap_evidence, future_target)
        
        try:
            text = llm_generate_text(llm_cfg, prompt).strip()
            if not text:
                text = "Not stated in the paper."
            append_text(paths["future_impact"], f"## {chap}\n\n{text}\n\n")
            
            ck.setdefault("future_impact_done_chapters", []).append(chap)
            ck["updated_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            _write_checkpoint(paths["checkpoint"], ck)
            
            _log(paths, f"future_impact chapter ok: {chap} sec={round(time.time()-t0,1)}")
        except Exception as e:
            ck.setdefault("errors", {})[f"future_impact::{chap}"] = str(e)
            _write_checkpoint(paths["checkpoint"], ck)
            _log(paths, f"future_impact chapter fail: {chap} err={e}")
            raise
    
    _notify(progress_cb, {"stage": "future_impact", "status": "done"})
    _notify(progress_cb, {"stage": "done", "mode": "full"})
    _log(paths, "done full")
    return paths
