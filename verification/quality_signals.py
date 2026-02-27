from __future__ import annotations
from typing import Dict, List, Tuple
import re

def _has_any(text_low: str, patterns: List[str]) -> bool:
    for p in patterns:
        if re.search(p, text_low):
            return True
    return False

def detect_missing_info(raw_text: str) -> List[str]:
    t = (raw_text or "")
    low = t.lower()

    missing: List[str] = []

    # Method detail
    if not _has_any(low, [r"\bmethod\b", r"\bmethods\b", r"\bmethodology\b", r"\bexperimental\b", r"\bsimulation\b"]):
        missing.append("Method section is unclear or missing")

    # Data or setup detail
    if not _has_any(low, [r"\bdataset\b", r"\bdata\b", r"\bsample\b", r"\bsetup\b", r"\bapparatus\b", r"\bmeasurement\b"]):
        missing.append("Data or experimental setup details are missing")

    # Baselines and comparisons
    if not _has_any(low, [r"\bbaseline\b", r"\bcompare\b", r"\bcomparison\b", r"\bstate of the art\b", r"\bsota\b"]):
        missing.append("Baselines or comparisons are missing")

    # Uncertainty, error bars, stats
    if not _has_any(low, [r"\buncertainty\b", r"\berror\b", r"\bconfidence interval\b", r"\bstandard deviation\b", r"\bp-value\b", r"\bsignificance\b"]):
        missing.append("Uncertainty or statistical evidence is missing")

    # Limitations
    if not _has_any(low, [r"\blimitation\b", r"\blimitations\b", r"\bfuture work\b", r"\bthreats to validity\b"]):
        missing.append("Limitations are not stated clearly")

    # Reproducibility cues
    if not _has_any(low, [r"\bcode\b", r"\bgithub\b", r"\breproduc\b", r"\bopen source\b", r"\bavailable at\b"]):
        missing.append("Code or reproducibility details are missing")

    return missing

def reliability_score(raw_text: str, missing: List[str]) -> int:
    # Simple scoring that is explainable.
    base = 80

    # Penalize missing items.
    base -= 10 * len(missing)

    # Bonus for strong signals
    low = (raw_text or "").lower()
    if "doi" in low:
        base += 3
    if "we measure" in low or "we measured" in low:
        base += 3
    if "we simulate" in low or "simulation" in low:
        base += 2
    if "limitations" in low:
        base += 2

    return max(0, min(100, base))
