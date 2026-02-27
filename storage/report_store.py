from __future__ import annotations
import os
from typing import Dict

def save_text(path: str, text: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

def load_text(path: str) -> str | None:
    if not os.path.exists(path):
        return None
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def report_paths(paper_dir: str) -> Dict[str, str]:
    out_dir = os.path.join(paper_dir, "reports")
    os.makedirs(out_dir, exist_ok=True)

    state_dir = os.path.join(out_dir, "_state")
    os.makedirs(state_dir, exist_ok=True)

    return {
        "dir": out_dir,
        "assistant": os.path.join(paper_dir, "assistant.json"),
        "pages": os.path.join(paper_dir, "pages.json"),

        "summary": os.path.join(out_dir, "summary_report.md"),
        "kid": os.path.join(out_dir, "kid_report.md"),
        "expert": os.path.join(out_dir, "expert_report.md"),
        "critique": os.path.join(out_dir, "critique_report.md"),
        "future_impact": os.path.join(out_dir, "future_impact_report.md"),
        "evidence": os.path.join(out_dir, "evidence.json"),

        "checkpoint": os.path.join(state_dir, "checkpoint.json"),
        "log": os.path.join(state_dir, "run_log.txt"),
    }

def save_text(path: str, text: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

def append_text(path: str, text: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        f.write(text)

def load_text(path: str) -> str:
    if not os.path.exists(path):
        return ""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()