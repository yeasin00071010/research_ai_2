"""
Error Tracking System

Creates error.json when failures occur in the pipeline.
Provides structured error logging and recovery information.
"""

from __future__ import annotations

import os
import json
from dataclasses import dataclass, field, asdict
from typing import Any, Dict, List, Optional
from datetime import datetime
from enum import Enum


class ErrorSeverity(str, Enum):
    """Severity levels for errors."""
    WARNING = "warning"
    ERROR = "error"
    CRITICAL = "critical"


class ErrorStage(str, Enum):
    """Pipeline stages where errors can occur."""
    DOWNLOAD = "download"
    PARSE = "parse"
    ASSISTANT = "assistant"
    REPORT = "report"
    UNKNOWN = "unknown"


@dataclass
class PipelineError:
    """Represents a single error in the pipeline."""
    stage: str
    severity: str
    message: str
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    details: Optional[Dict[str, Any]] = None
    recoverable: bool = True
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "stage": self.stage,
            "severity": self.severity,
            "message": self.message,
            "timestamp": self.timestamp,
            "details": self.details,
            "recoverable": self.recoverable,
        }


@dataclass
class ErrorReport:
    """Complete error report for a paper."""
    paper_id: str
    errors: List[Dict[str, Any]] = field(default_factory=list)
    warnings: List[Dict[str, Any]] = field(default_factory=list)
    first_error_at: Optional[str] = None
    last_error_at: Optional[str] = None
    error_count: int = 0
    warning_count: int = 0
    is_recoverable: bool = True
    
    def add_error(self, error: PipelineError) -> None:
        self.errors.append(error.to_dict())
        self.error_count += 1
        
        if self.first_error_at is None:
            self.first_error_at = error.timestamp
        self.last_error_at = error.timestamp
        
        if not error.recoverable:
            self.is_recoverable = False
    
    def add_warning(self, warning: PipelineError) -> None:
        self.warnings.append(warning.to_dict())
        self.warning_count += 1
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "paper_id": self.paper_id,
            "errors": self.errors,
            "warnings": self.warnings,
            "first_error_at": self.first_error_at,
            "last_error_at": self.last_error_at,
            "error_count": self.error_count,
            "warning_count": self.warning_count,
            "is_recoverable": self.is_recoverable,
        }


class ErrorTracker:
    """
    Tracks errors for a paper and persists to error.json.
    
    Usage:
        tracker = ErrorTracker(paper_dir, paper_id)
        tracker.add_error(ErrorStage.PARSE, ErrorSeverity.ERROR, "Failed to extract text")
        tracker.save()
    """
    
    def __init__(self, paper_dir: str, paper_id: str):
        self.paper_dir = paper_dir
        self.paper_id = paper_id
        self.error_json_path = os.path.join(paper_dir, "error.json")
        
        # Load existing errors if present
        self.report = self._load_existing()
    
    def _load_existing(self) -> ErrorReport:
        """Load existing error report if present."""
        if os.path.exists(self.error_json_path):
            try:
                with open(self.error_json_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                
                report = ErrorReport(
                    paper_id=data.get("paper_id", self.paper_id),
                    errors=data.get("errors", []),
                    warnings=data.get("warnings", []),
                    first_error_at=data.get("first_error_at"),
                    last_error_at=data.get("last_error_at"),
                    error_count=data.get("error_count", 0),
                    warning_count=data.get("warning_count", 0),
                    is_recoverable=data.get("is_recoverable", True),
                )
                return report
            except Exception:
                pass
        
        return ErrorReport(paper_id=self.paper_id)
    
    def add_error(
        self,
        stage: ErrorStage,
        severity: ErrorSeverity,
        message: str,
        details: Optional[Dict[str, Any]] = None,
        recoverable: bool = True,
    ) -> None:
        """Add an error to the report."""
        error = PipelineError(
            stage=stage.value,
            severity=severity.value,
            message=message,
            details=details,
            recoverable=recoverable,
        )
        self.report.add_error(error)
    
    def add_warning(
        self,
        stage: ErrorStage,
        message: str,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        """Add a warning to the report."""
        warning = PipelineError(
            stage=stage.value,
            severity=ErrorSeverity.WARNING.value,
            message=message,
            details=details,
            recoverable=True,
        )
        self.report.add_warning(warning)
    
    def has_errors(self) -> bool:
        """Check if there are any errors."""
        return self.report.error_count > 0
    
    def is_recoverable(self) -> bool:
        """Check if the pipeline can recover from errors."""
        return self.report.is_recoverable
    
    def get_summary(self) -> Dict[str, Any]:
        """Get a summary of errors."""
        return {
            "error_count": self.report.error_count,
            "warning_count": self.report.warning_count,
            "is_recoverable": self.report.is_recoverable,
            "last_error_at": self.report.last_error_at,
        }
    
    def save(self) -> str:
        """Save error report to error.json."""
        # Only create error.json if there are errors
        if not self.has_errors():
            # Remove error.json if it exists and no errors
            if os.path.exists(self.error_json_path):
                os.remove(self.error_json_path)
            return ""
        
        os.makedirs(self.paper_dir, exist_ok=True)
        
        with open(self.error_json_path, "w", encoding="utf-8") as f:
            json.dump(self.report.to_dict(), f, ensure_ascii=False, indent=2)
        
        return self.error_json_path
    
    def clear(self) -> None:
        """Clear all errors and remove error.json."""
        self.report = ErrorReport(paper_id=self.paper_id)
        if os.path.exists(self.error_json_path):
            os.remove(self.error_json_path)


def create_error_tracker(paper_dir: str, paper_id: str) -> ErrorTracker:
    """Factory function to create an ErrorTracker."""
    return ErrorTracker(paper_dir, paper_id)
