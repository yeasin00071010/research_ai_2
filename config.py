from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Dict, List
import os
import yaml


def load_settings(path: str = "settings.yaml") -> Dict[str, Any]:
    if not os.path.exists(path):
        raise FileNotFoundError(f"Missing {path} in the project root.")
    with open(path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    if not isinstance(data, dict):
        raise ValueError("settings.yaml must be a YAML object.")
    return data


@dataclass
class StoragePaths:
    data_dir: str
    papers_dir: str
    parsed_dir: str
    claims_dir: str
    graphs_dir: str
    runs_dir: str


@dataclass
class SourceFlags:
    arxiv: bool
    openalex: bool
    semantic_scholar: bool


@dataclass
class AppConfig:
    project_name: str
    domain: str
    sources: SourceFlags
    arxiv_categories: List[str]
    max_papers: int
    year_min: int
    year_max: int
    strict_source_policy: bool
    request_timeout_sec: int
    user_agent: str
    storage: StoragePaths


def build_config(settings: Dict[str, Any]) -> AppConfig:
    src = settings.get("sources_enabled", {}) or {}
    sources = SourceFlags(
        arxiv=bool(src.get("arxiv", True)),
        openalex=bool(src.get("openalex", False)),
        semantic_scholar=bool(src.get("semantic_scholar", False)),
    )

    arxiv = settings.get("arxiv", {}) or {}
    cats = [str(x).strip() for x in (arxiv.get("categories", []) or []) if str(x).strip()]

    storage = settings.get("storage", {}) or {}
    sp = StoragePaths(
        data_dir=str(storage.get("data_dir", "data")),
        papers_dir=str(storage.get("papers_dir", "data/papers")),
        parsed_dir=str(storage.get("parsed_dir", "data/parsed")),
        claims_dir=str(storage.get("claims_dir", "data/claims")),
        graphs_dir=str(storage.get("graphs_dir", "data/graphs")),
        runs_dir=str(storage.get("runs_dir", "data/runs")),
    )

    return AppConfig(
        project_name=str(settings.get("project_name", "research_ai")),
        domain=str(settings.get("domain", "")).strip() or "general",
        sources=sources,
        arxiv_categories=cats,
        max_papers=int(settings.get("max_papers", 5)),
        year_min=int(settings.get("year_min", 2018)),
        year_max=int(settings.get("year_max", 2026)),
        strict_source_policy=bool(settings.get("strict_source_policy", True)),
        request_timeout_sec=int(settings.get("request_timeout_sec", 25)),
        user_agent=str(settings.get("user_agent", "research-ai-v0")),
        storage=sp,
    )
