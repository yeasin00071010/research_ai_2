from __future__ import annotations
from typing import Dict, List

def _find_heading_index(low: str, headings: List[str]) -> int:
    for h in headings:
        needle = "\n" + h + "\n"
        i = low.find(needle)
        if i != -1:
            return i
    return -1

def split_sections(text: str) -> Dict[str, str]:
    t = text or ""
    low = t.lower()

    idx_abs = _find_heading_index(low, ["abstract"])
    idx_intro = _find_heading_index(low, ["introduction", "1 introduction"])
    idx_method = _find_heading_index(low, ["methods", "method", "methodology", "materials and methods"])
    idx_results = _find_heading_index(low, ["results", "results and discussion", "discussion"])
    idx_conc = _find_heading_index(low, ["conclusion", "conclusions", "limitations", "future work"])

    sections: Dict[str, str] = {"all_text": t}

    def cut(start: int, candidates: List[int]) -> str:
        ends = [c for c in candidates if c != -1 and c > start]
        end = min(ends) if ends else len(t)
        return t[start:end].strip()

    if idx_abs != -1:
        sections["abstract"] = cut(idx_abs, [idx_intro, idx_method, idx_results, idx_conc])

    if idx_intro != -1:
        sections["introduction"] = cut(idx_intro, [idx_method, idx_results, idx_conc])

    if idx_method != -1:
        sections["methods"] = cut(idx_method, [idx_results, idx_conc])

    if idx_results != -1:
        sections["results"] = cut(idx_results, [idx_conc])

    if idx_conc != -1:
        sections["tail"] = t[idx_conc:].strip()

    return sections
