"""
Enhanced Paper Extractor

Creates structured assistant.json with:
- metadata
- tl_dr (5 bullets)
- problem
- method
- results
- assumptions
- limitations
- failure_modes
- glossary (term → simple meaning)
- key_quotes (with page refs)
- provenance (chunk refs)
"""

from __future__ import annotations
from typing import Any, Dict, List, Optional
import os
import json
from datetime import datetime

from verification.quality_signals import detect_missing_info, reliability_score
from extractor.schema import validate_extraction
from extractor.llm_runner import llm_generate_json


# Extended schema for assistant.json (Phase 3)
ASSISTANT_REQUIRED_KEYS = [
    "paper_title",
    "tl_dr",
    "problem",
    "method",
    "results",
    "assumptions",
    "limitations",
    "failure_modes",
    "glossary",
    "key_quotes",
    "provenance",
    "metadata",
]


def _short(text: str, max_chars: int) -> str:
    t = (text or "").strip().replace("\n", " ")
    return t[:max_chars]


def _kidify(text: str, max_words: int) -> str:
    t = (text or "").strip().replace("\n", " ")
    t = t.replace("(", "").replace(")", "")
    words = [w for w in t.split() if w]
    return " ".join(words[:max_words])


def _safe_load_pages_text(paper_dir: str, max_pages: int = 3, max_chars: int = 2000) -> str:
    pages_path = os.path.join(paper_dir, "pages.json")
    if not os.path.exists(pages_path):
        return ""
    try:
        with open(pages_path, "r", encoding="utf-8") as f:
            pages = json.load(f)

        # Support both shapes:
        # - list: [{"page_number":1,"text":"..."}, ...]
        # - dict: {"pages":[...], "meta":{...}}
        if isinstance(pages, dict):
            pages = pages.get("pages", [])

        text = ""
        for p in (pages or [])[:max_pages]:
            text += (p.get("text") or "") + "\n"
        return text.strip()[:max_chars]
    except Exception:
        return ""


def _extract_key_quotes(pages_text: str, max_quotes: int = 5) -> List[Dict[str, Any]]:
    """Extract key quotes with page references from pages text."""
    quotes = []
    
    # Simple heuristic: look for quoted text or notable sentences
    import re
    
    # Find quoted text
    quoted = re.findall(r'"([^"]+)"', pages_text)
    for q in quoted[:max_quotes]:
        if len(q) > 30:  # Only substantial quotes
            quotes.append({
                "text": q,
                "page_ref": "inferred",
                "context": "quoted",
            })
    
    return quotes[:max_quotes]


def _extract_glossary(text: str, max_terms: int = 10) -> Dict[str, str]:
    """Extract technical terms and their simple meanings."""
    # Common technical terms that should be defined
    common_terms = {
        "ml": "machine learning",
        "ai": "artificial intelligence",
        "dl": "deep learning",
        "nn": "neural network",
        "cnn": "convolutional neural network",
        "rnn": "recurrent neural network",
        "nlp": "natural language processing",
        "cv": "computer vision",
        "api": "application programming interface",
        "gpu": "graphics processing unit",
        "cpu": "central processing unit",
        "ram": "random access memory",
    }
    
    text_lower = text.lower()
    found_terms = {}
    
    for term, definition in common_terms.items():
        if f" {term} " in f" {text_lower} " or f"({term})" in text_lower:
            if len(found_terms) < max_terms:
                found_terms[term] = definition
    
    return found_terms


def _create_fallback_assistant(out_path: str, paper_dir: str, reason: str, err: str | None = None) -> Dict[str, Any]:
    """Create fallback assistant.json when extraction fails."""
    summary = _safe_load_pages_text(paper_dir) or "Not stated"

    fallback: Dict[str, Any] = {
        "status": "fallback",
        "reason": reason,
        "error": err,
        "paper_title": "Untitled",
        "tl_dr": [
            "Could not extract summary",
            "Please review the paper manually",
            "Extraction failed at: " + reason,
        ],
        "problem": "Not stated",
        "method": "Not stated",
        "results": "Not stated",
        "assumptions": [],
        "limitations": "Not clearly stated",
        "failure_modes": ["Extraction failure - manual review required"],
        "glossary": {},
        "key_quotes": [],
        "provenance": {"error": reason},
        "metadata": {
            "created_at": datetime.utcnow().isoformat() + "Z",
            "extraction_version": "2.0",
            "fallback": True,
        },
    }

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(fallback, f, ensure_ascii=False, indent=2)

    return fallback


def extract_for_paper_dir(
    paper_dir: str,
    llm_cfg: Dict[str, Any],
    assistant_cfg: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Extract structured assistant.json from paper directory.
    
    Creates the new structured format with all required fields:
    - metadata (extraction info)
    - tl_dr (5 bullet summary)
    - problem, method, results
    - assumptions, limitations, failure_modes
    - glossary, key_quotes, provenance
    """
    meta_path = os.path.join(paper_dir, "meta.json")
    raw_path = os.path.join(paper_dir, "raw.txt")
    sec_path = os.path.join(paper_dir, "sections.json")
    pages_path = os.path.join(paper_dir, "pages.json")
    out_path = os.path.join(paper_dir, "assistant.json")

    # Still produce assistant.json even if inputs are missing
    if not os.path.exists(meta_path) or not os.path.exists(pages_path):
        return _create_fallback_assistant(
            out_path,
            paper_dir,
            reason="missing_inputs",
            err="paper_dir is missing meta.json or pages.json",
        )

    with open(meta_path, "r", encoding="utf-8") as f:
        meta = json.load(f)

    # Load pages for text extraction
    pages_text = _safe_load_pages_text(paper_dir, max_pages=10, max_chars=15000)
    
    # Load raw text if available
    raw = ""
    if os.path.exists(raw_path):
        try:
            with open(raw_path, "r", encoding="utf-8") as f:
                raw = f.read()
        except Exception:
            pass

    sections: Dict[str, Any] = {}
    if os.path.exists(sec_path):
        try:
            with open(sec_path, "r", encoding="utf-8") as f:
                sections = json.load(f)
        except Exception:
            sections = {}

    title = (meta.get("title") or meta.get("paper_title") or "").strip()
    abstract = (sections.get("abstract") or meta.get("summary") or "").strip()
    intro = (sections.get("introduction") or "").strip()
    methods = (sections.get("methods") or "").strip()
    results = (sections.get("results") or "").strip()

    missing = detect_missing_info(raw or pages_text)
    score = reliability_score(raw or pages_text, missing)

    # Default extraction
    extraction: Dict[str, Any] = {
        "paper_title": title or "Untitled",
        "tl_dr": [
            _short(abstract or intro, 150) or "Could not extract summary",
            "Method: " + (_short(methods, 100) or "Not stated"),
            "Results: " + (_short(results, 100) or "Not stated"),
            "Limitations: " + ("Stated" if any("Limitations" in m for m in missing) else "Not clearly stated"),
            "Confidence score: " + str(score) + "/100",
        ],
        "problem": _short(intro or abstract, 400) or "Not clear from extracted text",
        "method": _short(methods, 420) or "Not clearly stated",
        "results": _short(results or abstract, 500) or "Not clearly stated",
        "assumptions": [],
        "limitations": "Not clearly stated" if any("Limitations" in m for m in missing) else "Mentions limitations or future work",
        "failure_modes": [],
        "glossary": _extract_glossary(raw or pages_text),
        "key_quotes": _extract_key_quotes(pages_text),
        "provenance": {"source": "extraction", "pages_used": min(10, len(pages_text) // 2000)},
        "metadata": {
            "created_at": datetime.utcnow().isoformat() + "Z",
            "extraction_version": "2.0",
            "reliability_score": score,
            "missing_signals": missing,
        },
    }

    # Use LLM if enabled
    if bool(llm_cfg.get("enabled", False)):
        provider = str(llm_cfg.get("provider", "ollama"))
        if provider == "ollama":
            base_url = str(llm_cfg.get("base_url", "http://127.0.0.1:11434")).rstrip("/")
            model = str(llm_cfg.get("model", "mistral:latest"))
            timeout_sec = int(llm_cfg.get("timeout_sec", 120))

            prompt = f"""
You are a research assistant. Output only JSON.
Use only the given paper text. Do not invent facts.
If a field is unknown, write "Not stated" or use empty array [].

Return JSON with EXACTLY these keys:
- paper_title: string
- tl_dr: array of 5 strings (bullet points)
- problem: string (what problem this paper solves)
- method: string (how they solved it)
- results: string (what they discovered)
- assumptions: array of strings (what assumptions they made)
- limitations: string (what are the limitations)
- failure_modes: array of strings (how this approach could fail)
- glossary: object with term->simple_meaning
- key_quotes: array of objects with text and page_ref

Paper title: {title}

Abstract:
{abstract[:1200]}

Introduction (truncated):
{intro[:800]}

Methods:
{methods[:800]}

Results:
{results[:800]}

Missing info detected by system:
{missing}

Reliability score by system:
{score}
""".strip()

            try:
                llm_obj = llm_generate_json(llm_cfg, prompt)
                if isinstance(llm_obj, dict) and llm_obj:
                    # Merge LLM extraction with defaults
                    for key in ASSISTANT_REQUIRED_KEYS:
                        if key in llm_obj and llm_obj[key]:
                            extraction[key] = llm_obj[key]
                    
                    # Always update metadata
                    extraction["metadata"]["llm_extraction"] = True
                    extraction["status"] = "llm"
                else:
                    extraction["status"] = "baseline"
                    extraction["reason"] = "llm_returned_empty"
            except Exception as e:
                extraction["status"] = "baseline"
                extraction["reason"] = "llm_exception"
                extraction["error"] = str(e)
        else:
            extraction["status"] = "baseline"
            extraction["reason"] = "unsupported_provider"

    # Always write assistant.json
    try:
        # Validate required keys
        extraction = validate_extraction_v2(extraction)
        os.makedirs(paper_dir, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(extraction, f, ensure_ascii=False, indent=2)
        return extraction
    except Exception as e:
        return _create_fallback_assistant(out_path, paper_dir, reason="assistant_write_failed", err=str(e))


def validate_extraction_v2(obj: Dict[str, Any]) -> Dict[str, Any]:
    """Validate extraction has all required v2 keys."""
    if not isinstance(obj, dict):
        raise ValueError("extraction must be a JSON object")

    # Check for required keys
    for k in ["paper_title", "problem", "method", "results", "limitations"]:
        if k not in obj:
            obj[k] = "Not stated"
    
    # Ensure lists
    if not isinstance(obj.get("tl_dr"), list):
        obj["tl_dr"] = ["Summary not available"]
    
    if not isinstance(obj.get("assumptions"), list):
        obj["assumptions"] = []
    
    if not isinstance(obj.get("failure_modes"), list):
        obj["failure_modes"] = []
    
    if not isinstance(obj.get("key_quotes"), list):
        obj["key_quotes"] = []
    
    # Ensure dicts
    if not isinstance(obj.get("glossary"), dict):
        obj["glossary"] = {}
    
    if not isinstance(obj.get("provenance"), dict):
        obj["provenance"] = {}
    
    if not isinstance(obj.get("metadata"), dict):
        obj["metadata"] = {}
    
    # Ensure metadata has required fields
    obj["metadata"]["validated_at"] = datetime.utcnow().isoformat() + "Z"
    obj["metadata"]["extraction_version"] = "2.0"
    
    return obj
