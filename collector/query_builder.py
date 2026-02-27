from __future__ import annotations
from typing import List

def build_arxiv_query(topic: str, categories: List[str]) -> str:
    t = (topic or "").strip()
    parts = []
    if t:
        parts.append(f'(ti:"{t}" OR abs:"{t}")')
    if categories:
        parts.append("(" + " OR ".join([f"cat:{c}" for c in categories]) + ")")
    return " AND ".join(parts) if parts else "all:*"
