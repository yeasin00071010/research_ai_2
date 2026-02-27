from __future__ import annotations

import os
import json
from pathlib import Path
import streamlit as st

from config import load_settings, build_config
from orchestrator.v1_search import v1_search_rank_and_parse
from parser.pdf_parser import ensure_pages_json
from extractor.paper_extractor import extract_for_paper_dir
from reporting.report_builder import build_reports_for_paper_dir
from storage.report_store import report_paths, load_text


BASE_DIR = Path(__file__).resolve().parents[1]
os.chdir(BASE_DIR)

st.set_page_config(page_title="Research AI Assistant", layout="wide")
st.title("Research AI Assistant")

try:
    settings = load_settings("settings.yaml")
    cfg = build_config(settings)
except Exception as e:
    st.error(f"Config load failed: {e}")
    st.stop()

assistant_cfg = settings.get("assistant", {}) or {}
llm_cfg = settings.get("llm", {}) or {}

# Session state
if "last_run" not in st.session_state:
    st.session_state.last_run = None
if "ui_msg" not in st.session_state:
    st.session_state.ui_msg = {}

with st.sidebar:
    st.subheader("Search")
    wide_k = st.slider("Wide fetch count", 100, 5000, 1200, 100)
    top_k = st.slider("Top results shown", 5, 80, 20, 1)
    auto_n = st.slider(
        "Auto download + parse top N",
        0,
        50,
        int(assistant_cfg.get("auto_extract_top_n", 3)),
        1,
    )

    st.subheader("LLM")
    use_llm = st.toggle("Use local LLM (Ollama)", value=bool(llm_cfg.get("enabled", False)))
    llm_cfg["enabled"] = use_llm

    if use_llm:
        llm_cfg["provider"] = llm_cfg.get("provider", "ollama")
        llm_cfg["base_url"] = llm_cfg.get("base_url", "http://127.0.0.1:11434")
        llm_cfg["model"] = llm_cfg.get("model", "mistral:latest")
        llm_cfg["timeout_sec"] = int(llm_cfg.get("timeout_sec", 300))
        st.caption("Ollama must be running and the model must be pulled.")
    else:
        st.caption("LLM off. Only parsing + basic extraction will run.")

query = st.text_input(
    "Query",
    placeholder="Examples: gravity dark matter, hall thruster discharge plasma, ion propulsion",
)

col_run, col_clear = st.columns([1, 1])
run_btn = col_run.button("Search", type="primary")
clear_btn = col_clear.button("Clear results")

if clear_btn:
    st.session_state.last_run = None
    st.session_state.ui_msg = {}
    st.rerun()

def _ensure_pages_for_dir(paper_dir: str) -> None:
    pdf_path = os.path.join(paper_dir, "paper.pdf")
    if os.path.exists(pdf_path):
        with open(pdf_path, "rb") as f:
            pdf_bytes = f.read()
        ensure_pages_json(paper_dir, pdf_bytes)
    else:
        ensure_pages_json(paper_dir, None)

if run_btn:
    q = (query or "").strip()
    if not q:
        st.error("Enter a query.")
    else:
        with st.spinner("Searching, reranking, downloading, parsing, building assistant.json..."):
            out = v1_search_rank_and_parse(
                cfg,
                q,
                wide_k=wide_k,
                top_k=top_k,
                auto_parse_top_n=auto_n,
            )

            # Only do: pages.json + assistant.json during search
            # Do NOT auto-generate long reports here
            for r in out.get("results", []):
                if not (r.get("parsed") and r.get("saved_dir")):
                    continue

                paper_dir = r["saved_dir"]

                try:
                    _ensure_pages_for_dir(paper_dir)
                except Exception as e:
                    r["pages_error"] = str(e)

                try:
                    extract_for_paper_dir(
                        paper_dir,
                        llm_cfg=llm_cfg,
                        assistant_cfg=assistant_cfg,
                    )
                except Exception as e:
                    r["assistant_error"] = str(e)

            st.session_state.last_run = out

out = st.session_state.last_run
if not out:
    st.info("Type a query and press Search.")
    st.stop()

st.success(
    f"Candidates fetched: {out.get('wide_candidates', 0)}  |  "
    f"Showing: {out.get('top_k', 0)}  |  "
    f"Auto parsed: {out.get('auto_parse_top_n', 0)}"
)

for r in out.get("results", []):
    title = (r.get("title") or "Untitled").strip()
    status = "parsed" if r.get("parsed") else ("failed" if r.get("parse_error") else "not parsed")
    head = f"{r.get('rank', '?')}. {title} | score={float(r.get('score', 0.0)):.4f} | {status}"

    paper_dir = r.get("saved_dir") or ""
    ui_key = paper_dir or f"rank::{r.get('rank', '?')}"
    st.session_state.ui_msg.setdefault(ui_key, "")

    with st.expander(head, expanded=(int(r.get("rank", 999)) <= 2)):
        st.write(f"Published: {r.get('published','')}")
        st.write(f"Authors: {', '.join(r.get('authors', []))}")
        st.write(f"Categories: {', '.join(r.get('categories', []))}")
        st.write(f"PDF: {r.get('pdf_url','')}")

        if r.get("parse_error"):
            st.error(r["parse_error"])
            continue

        if paper_dir:
            st.write(f"Saved folder: {paper_dir}")

        if r.get("pages_error"):
            st.error(f"Pages error: {r['pages_error']}")
        if r.get("assistant_error"):
            st.error(f"Assistant error: {r['assistant_error']}")

        # Show file readiness checklist
        if paper_dir:
            meta_ok = os.path.exists(os.path.join(paper_dir, "meta.json"))
            pdf_ok = os.path.exists(os.path.join(paper_dir, "paper.pdf"))
            pages_ok = os.path.exists(os.path.join(paper_dir, "pages.json"))
            asst_ok = os.path.exists(os.path.join(paper_dir, "assistant.json"))

            st.write(f"Files: meta={'OK' if meta_ok else 'missing'} | pdf={'OK' if pdf_ok else 'missing'} | pages={'OK' if pages_ok else 'missing'} | assistant={'OK' if asst_ok else 'missing'}")

        # Report generation controls (preview / summary / full)
        if paper_dir and bool(llm_cfg.get("enabled", False)):
            c1, c2, c3 = st.columns(3)
            run_preview = c1.button("Fast preview", key=f"prev::{ui_key}")
            run_summary = c2.button("Build summary (4–5 pages)", key=f"sum::{ui_key}")
            run_full = c3.button("Build full reports (30–40 pages)", key=f"full::{ui_key}")

            status_box = st.empty()
            prog = st.progress(0)

            def progress_cb(evt: dict):
                stage = evt.get("stage", "")
                if stage in ("summary", "kid", "expert"):
                    chap = evt.get("chapter", "")
                    i = int(evt.get("i", 0) or 0)
                    n = int(evt.get("n", 0) or 0)
                    if n > 0:
                        prog.progress(min(1.0, i / n))
                    status_box.write(f"{stage} | {i}/{n} | {chap}")
                elif stage == "start":
                    status_box.write("starting...")
                    prog.progress(0)
                elif stage == "done":
                    status_box.write("done")
                    prog.progress(1)

            if run_preview or run_summary or run_full:
                mode = "preview" if run_preview else ("summary" if run_summary else "full")
                try:
                    build_reports_for_paper_dir(
                        paper_dir,
                        llm_cfg=llm_cfg,
                        assistant_cfg=assistant_cfg,
                        run_mode=mode,
                        progress_cb=progress_cb,
                    )
                    st.session_state.ui_msg[ui_key] = f"Reports updated: {mode}"
                except Exception as e:
                    st.session_state.ui_msg[ui_key] = f"Report error: {e}"

            if st.session_state.ui_msg.get(ui_key):
                st.info(st.session_state.ui_msg[ui_key])

        # Render assistant or fallback
        a_path = os.path.join(paper_dir, "assistant.json") if paper_dir else ""
        if not (a_path and os.path.exists(a_path)):
            st.subheader("Abstract (fallback)")
            st.write((r.get("summary") or "")[:1500])
            continue

        with open(a_path, "r", encoding="utf-8") as f:
            a = json.load(f)

        paths = report_paths(paper_dir) if paper_dir else {}
        summary_text = load_text(paths.get("summary", "")) if paths else ""
        kid_text = load_text(paths.get("kid", "")) if paths else ""
        expert_text = load_text(paths.get("expert", "")) if paths else ""

        tabs = st.tabs(["Overview", "Summary", "Kid report", "Expert report", "Evidence"])

        with tabs[0]:
            c1, c2 = st.columns([2, 1])
            with c1:
                st.subheader("Assistant summary")
                st.write(a.get("one_line", ""))

            with c2:
                st.subheader("Reliability")
                st.metric("Score", float(a.get("reliability_score", 0.0)))

            st.subheader("Problem")
            st.write(a.get("problem", ""))

            st.subheader("Method")
            st.write(a.get("method", ""))

            st.subheader("Key results")
            st.write(a.get("key_results", ""))

            st.subheader("Limitations")
            st.write(a.get("limitations", ""))

            st.subheader("Missing info")
            missing = a.get("missing_info", [])
            if missing:
                for m in missing:
                    st.write(f"- {m}")
            else:
                st.write("No major missing signals detected.")

        with tabs[1]:
            if summary_text:
                st.markdown(summary_text)
            else:
                st.write("Summary not generated. Click Build summary.")

        with tabs[2]:
            if kid_text:
                st.markdown(kid_text)
            else:
                st.write("Kid report not generated. Click Build full reports.")

        with tabs[3]:
            if expert_text:
                st.markdown(expert_text)
            else:
                st.write("Expert report not generated. Click Build full reports.")

        with tabs[4]:
            if paths:
                ev_path = paths.get("evidence", "")
                if ev_path and os.path.exists(ev_path):
                    with open(ev_path, "r", encoding="utf-8") as f:
                        st.json(json.load(f))
                else:
                    st.write("Evidence not generated.")
            else:
                st.write("Evidence not available.")
