"""
FastAPI Service for Research AI Backend

Endpoints:
- POST /search
- POST /paper/upload
- POST /paper/ingest
- POST /paper/process
- GET /paper/{id}/status
- GET /paper/{id}/result

Features:
- API key auth
- Job queue
- Concurrency safety
- Caching by prompt hash
"""

from __future__ import annotations

import os
import json
import hashlib
import uuid
from typing import Any, Dict, List, Optional
from datetime import datetime
from dataclasses import dataclass, field
from enum import Enum

from fastapi import FastAPI, HTTPException, Depends, Header, BackgroundTasks
from pydantic import BaseModel, Field
import uvicorn


# Configuration
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", "8000"))
API_KEY = os.getenv("API_KEY", "")
PAPERS_DIR = os.getenv("PAPERS_DIR", "data/papers")
VECTORS_DIR = os.getenv("VECTORS_DIR", "data/vectors")


app = FastAPI(
    title="Research AI Backend",
    description="AI-powered research paper analysis API",
    version="2.0.0",
)


class JobStatus(str, Enum):
    """Job status."""
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class Job:
    """Background job."""
    id: str
    job_type: str
    status: JobStatus
    paper_id: Optional[str] = None
    result: Optional[Dict[str, Any]] = None
    error: Optional[str] = None
    created_at: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    updated_at: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")


# In-memory job store (use Redis in production)
jobs: Dict[str, Job] = {}


# Request models
class SearchRequest(BaseModel):
    """Search request."""
    query: str = Field(..., description="Search query")
    top_k: int = Field(5, description="Number of results")
    recency_boost: float = Field(0.1, description="Recency boost factor")


class UploadRequest(BaseModel):
    """Upload paper request."""
    paper_id: str = Field(..., description="Paper ID")
    title: str = Field(..., description="Paper title")
    pdf_url: Optional[str] = Field(None, description="PDF URL")
    metadata: Dict[str, Any] = Field(default_factory=dict)


class IngestRequest(BaseModel):
    """Ingest paper request."""
    paper_id: str = Field(..., description="Paper ID")


class ProcessRequest(BaseModel):
    """Process paper request."""
    paper_id: str = Field(..., description="Paper ID")
    modes: List[str] = Field(default_factory=lambda: ["summary"])


# Response models
class SearchResponse(BaseModel):
    """Search response."""
    results: List[Dict[str, Any]]
    total: int


class JobResponse(BaseModel):
    """Job response."""
    id: str
    status: str
    paper_id: Optional[str]
    result: Optional[Dict[str, Any]]
    error: Optional[str]
    created_at: str
    updated_at: str


class StatusResponse(BaseModel):
    """Status response."""
    paper_id: str
    status: str
    files: Dict[str, bool]


# Authentication
async def verify_api_key(x_api_key: str = Header(None)):
    """Verify API key."""
    if API_KEY and x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")
    return True


# Helper functions
def _get_paper_dir(paper_id: str) -> str:
    """Get paper directory."""
    return os.path.join(PAPERS_DIR, paper_id)


def _load_paper_status(paper_id: str) -> Dict[str, Any]:
    """Load paper status."""
    paper_dir = _get_paper_dir(paper_id)
    
    return {
        "paper_id": paper_id,
        "exists": os.path.isdir(paper_dir),
        "meta": os.path.exists(os.path.join(paper_dir, "meta.json")),
        "pdf": os.path.exists(os.path.join(paper_dir, "paper.pdf")),
        "pages": os.path.exists(os.path.join(paper_dir, "pages.json")),
        "assistant": os.path.exists(os.path.join(paper_dir, "assistant.json")),
        "reports": os.path.isdir(os.path.join(paper_dir, "reports")),
    }


# API endpoints
@app.get("/")
async def root():
    """Root endpoint."""
    return {"message": "Research AI Backend v2.0", "docs": "/docs"}


@app.get("/health")
async def health():
    """Health check."""
    return {"status": "healthy", "timestamp": datetime.utcnow().isoformat() + "Z"}


@app.post("/search", response_model=SearchResponse)
async def search(
    request: SearchRequest,
    auth: bool = Depends(verify_api_key),
):
    """Search papers."""
    from storage.vector_store import create_vector_store
    
    try:
        store = create_vector_store(VECTORS_DIR)
        results = store.search(request.query, request.top_k, request.recency_boost)
        
        return SearchResponse(
            results=[
                {
                    "paper_id": r.paper_id,
                    "content": r.content,
                    "score": r.score,
                    "metadata": r.metadata,
                }
                for r in results
            ],
            total=len(results),
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/paper/upload", response_model=JobResponse)
async def upload_paper(
    request: UploadRequest,
    background_tasks: BackgroundTasks,
    auth: bool = Depends(verify_api_key),
):
    """Upload paper metadata."""
    job_id = str(uuid.uuid4())[:10]
    
    # Create job
    job = Job(
        id=job_id,
        job_type="upload",
        status=JobStatus.PENDING,
        paper_id=request.paper_id,
    )
    jobs[job_id] = job
    
    # Schedule background task
    background_tasks.add_task(_process_upload, job_id, request)
    
    return JobResponse(
        id=job.id,
        status=job.status.value,
        paper_id=job.paper_id,
        result=job.result,
        error=job.error,
        created_at=job.created_at,
        updated_at=job.updated_at,
    )


async def _process_upload(job_id: str, request: UploadRequest):
    """Process upload in background."""
    job = jobs.get(job_id)
    if not job:
        return
    
    try:
        job.status = JobStatus.PROCESSING
        job.updated_at = datetime.utcnow().isoformat() + "Z"
        
        # Save paper metadata
        paper_dir = _get_paper_dir(request.paper_id)
        os.makedirs(paper_dir, exist_ok=True)
        
        meta = {
            "paper_id": request.paper_id,
            "title": request.title,
            "pdf_url": request.pdf_url,
            "metadata": request.metadata,
            "uploaded_at": datetime.utcnow().isoformat() + "Z",
        }
        
        with open(os.path.join(paper_dir, "meta.json"), "w", encoding="utf-8") as f:
            json.dump(meta, f, ensure_ascii=False, indent=2)
        
        job.status = JobStatus.COMPLETED
        job.result = {"paper_id": request.paper_id, "saved_dir": paper_dir}
        
    except Exception as e:
        job.status = JobStatus.FAILED
        job.error = str(e)
    
    job.updated_at = datetime.utcnow().isoformat() + "Z"


@app.post("/paper/ingest", response_model=JobResponse)
async def ingest_paper(
    request: IngestRequest,
    background_tasks: BackgroundTasks,
    auth: bool = Depends(verify_api_key),
):
    """Ingest and parse paper."""
    job_id = str(uuid.uuid4())[:10]
    
    job = Job(
        id=job_id,
        job_type="ingest",
        status=JobStatus.PENDING,
        paper_id=request.paper_id,
    )
    jobs[job_id] = job
    
    background_tasks.add_task(_process_ingest, job_id, request)
    
    return JobResponse(
        id=job.id,
        status=job.status.value,
        paper_id=job.paper_id,
        result=job.result,
        error=job.error,
        created_at=job.created_at,
        updated_at=job.updated_at,
    )


async def _process_ingest(job_id: str, request: IngestRequest):
    """Process ingest in background."""
    job = jobs.get(job_id)
    if not job:
        return
    
    try:
        job.status = JobStatus.PROCESSING
        job.updated_at = datetime.utcnow().isoformat() + "Z"
        
        paper_dir = _get_paper_dir(request.paper_id)
        
        # Parse PDF
        from parser.pdf_parser import ensure_pages_json
        
        pdf_path = os.path.join(paper_dir, "paper.pdf")
        if not os.path.exists(pdf_path):
            raise FileNotFoundError("PDF file not found")
        
        with open(pdf_path, "rb") as f:
            pdf_bytes = f.read()
        
        ensure_pages_json(paper_dir, pdf_bytes)
        
        job.status = JobStatus.COMPLETED
        job.result = {"paper_id": request.paper_id, "parsed": True}
        
    except Exception as e:
        job.status = JobStatus.FAILED
        job.error = str(e)
    
    job.updated_at = datetime.utcnow().isoformat() + "Z"


@app.post("/paper/process", response_model=JobResponse)
async def process_paper(
    request: ProcessRequest,
    background_tasks: BackgroundTasks,
    auth: bool = Depends(verify_api_key),
):
    """Process paper and generate reports."""
    job_id = str(uuid.uuid4())[:10]
    
    job = Job(
        id=job_id,
        job_type="process",
        status=JobStatus.PENDING,
        paper_id=request.paper_id,
    )
    jobs[job_id] = job
    
    background_tasks.add_task(_process_paper, job_id, request)
    
    return JobResponse(
        id=job.id,
        status=job.status.value,
        paper_id=job.paper_id,
        result=job.result,
        error=job.error,
        created_at=job.created_at,
        updated_at=job.updated_at,
    )


async def _process_paper(job_id: str, request: ProcessRequest):
    """Process paper in background."""
    job = jobs.get(job_id)
    if not job:
        return
    
    try:
        job.status = JobStatus.PROCESSING
        job.updated_at = datetime.utcnow().isoformat() + "Z"
        
        paper_dir = _get_paper_dir(request.paper_id)
        
        # Load config
        from config import load_settings
        settings = load_settings("settings.yaml")
        llm_cfg = settings.get("llm", {})
        assistant_cfg = settings.get("assistant", {})
        
        # Generate reports
        from reporting.report_builder import build_reports_for_paper_dir
        
        for mode in request.modes:
            try:
                build_reports_for_paper_dir(
                    paper_dir,
                    llm_cfg=llm_cfg,
                    assistant_cfg=assistant_cfg,
                    run_mode=mode,
                )
            except Exception as e:
                job.error = str(e)
        
        job.status = JobStatus.COMPLETED
        job.result = {"paper_id": request.paper_id, "modes": request.modes}
        
    except Exception as e:
        job.status = JobStatus.FAILED
        job.error = str(e)
    
    job.updated_at = datetime.utcnow().isoformat() + "Z"


@app.get("/paper/{paper_id}/status", response_model=StatusResponse)
async def get_paper_status(
    paper_id: str,
    auth: bool = Depends(verify_api_key),
):
    """Get paper status."""
    status = _load_paper_status(paper_id)
    
    return StatusResponse(
        paper_id=paper_id,
        status="ready" if status.get("assistant") else "not_ready",
        files=status,
    )


@app.get("/paper/{paper_id}/result")
async def get_paper_result(
    paper_id: str,
    report_type: str = "summary",
    auth: bool = Depends(verify_api_key),
):
    """Get paper result/report."""
    paper_dir = _get_paper_dir(paper_id)
    
    if report_type == "summary":
        path = os.path.join(paper_dir, "reports", "summary_report.md")
    elif report_type == "kid":
        path = os.path.join(paper_dir, "reports", "kid_report.md")
    elif report_type == "expert":
        path = os.path.join(paper_dir, "reports", "expert_report.md")
    elif report_type == "critique":
        path = os.path.join(paper_dir, "reports", "critique_report.md")
    elif report_type == "future_impact":
        path = os.path.join(paper_dir, "reports", "future_impact_report.md")
    elif report_type == "assistant":
        path = os.path.join(paper_dir, "assistant.json")
    elif report_type == "graph":
        path = os.path.join(paper_dir, "graph.json")
    else:
        raise HTTPException(status_code=400, detail=f"Unknown report type: {report_type}")
    
    if not os.path.exists(path):
        raise HTTPException(status_code=404, detail="Report not found")
    
    # Return appropriate content
    if path.endswith(".json"):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    else:
        with open(path, "r", encoding="utf-8") as f:
            return {"content": f.read()}


@app.get("/job/{job_id}", response_model=JobResponse)
async def get_job_status(
    job_id: str,
    auth: bool = Depends(verify_api_key),
):
    """Get job status."""
    job = jobs.get(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    return JobResponse(
        id=job.id,
        status=job.status.value,
        paper_id=job.paper_id,
        result=job.result,
        error=job.error,
        created_at=job.created_at,
        updated_at=job.updated_at,
    )


def run_server():
    """Run the server."""
    uvicorn.run(app, host=API_HOST, port=API_PORT)


if __name__ == "__main__":
    run_server()
