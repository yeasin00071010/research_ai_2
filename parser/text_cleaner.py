from __future__ import annotations
import re

def clean_text(text: str) -> str:
    t = text or ""
    t = t.replace("\r", "\n")
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()
