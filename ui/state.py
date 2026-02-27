from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Dict, List
import threading


@dataclass
class RunStatus:
    run_id: str
    topic: str
    stage: str = "queued"
    progress_now: int = 0
    progress_total: int = 0
    saved: List[Dict[str, Any]] = field(default_factory=list)
    failed: List[Dict[str, Any]] = field(default_factory=list)
    logs: List[str] = field(default_factory=list)
    done: bool = False
    error: str = ""


_RUNS: Dict[str, RunStatus] = {}
_LOCK = threading.Lock()


def create_run(run_id: str, topic: str) -> RunStatus:
    with _LOCK:
        rs = RunStatus(run_id=run_id, topic=topic)
        _RUNS[run_id] = rs
        return rs


def get_run(run_id: str) -> RunStatus | None:
    with _LOCK:
        return _RUNS.get(run_id)


def update_run(run_id: str, **kwargs) -> None:
    with _LOCK:
        rs = _RUNS.get(run_id)
        if not rs:
            return
        for k, v in kwargs.items():
            if hasattr(rs, k):
                setattr(rs, k, v)


def add_log(run_id: str, msg: str) -> None:
    with _LOCK:
        rs = _RUNS.get(run_id)
        if not rs:
            return
        rs.logs.append(msg)
        if len(rs.logs) > 200:
            rs.logs = rs.logs[-200:]
