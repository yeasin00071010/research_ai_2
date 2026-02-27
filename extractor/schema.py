from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Dict, List

REQUIRED_KEYS = [
    "paper_title",
    "one_line",
    "problem",
    "method",
    "key_results",
    "limitations",
    "missing_info",
    "reliability_score",
    "kid_explanation",
]

def validate_extraction(obj: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(obj, dict):
        raise ValueError("extraction must be a JSON object")

    for k in REQUIRED_KEYS:
        if k not in obj:
            raise ValueError(f"missing key: {k}")

    if not isinstance(obj["missing_info"], list):
        raise ValueError("missing_info must be a list")

    score = obj.get("reliability_score", 0)
    try:
        score = int(score)
    except Exception:
        score = 0
    obj["reliability_score"] = max(0, min(100, score))

    return obj
