"""
Pipeline Checkpoint System

Provides idempotent stage markers:
- stage_download.done
- stage_parse.done
- stage_assistant.done
- stage_report.done

Each stage can be resumed safely after failure.
"""

from __future__ import annotations

import os
import json
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional
from datetime import datetime
from enum import Enum


class Stage(str, Enum):
    """Pipeline stages with checkpoint support."""
    DOWNLOAD = "download"
    PARSE = "parse"
    ASSISTANT = "assistant"
    REPORT = "report"


@dataclass
class StageCheckpoint:
    """Represents the state of a pipeline stage."""
    stage: str
    started_at: Optional[str] = None
    completed_at: Optional[str] = None
    error: Optional[str] = None
    retry_count: int = 0
    metadata: Dict[str, Any] = field(default_factory=dict)


class PipelineCheckpoint:
    """
    Manages pipeline stage checkpoints for resume-safe operation.
    
    Creates .done markers and metadata files for each stage.
    """
    
    def __init__(self, paper_dir: str):
        self.paper_dir = paper_dir
        self.checkpoint_dir = os.path.join(paper_dir, "_checkpoints")
        os.makedirs(self.checkpoint_dir, exist_ok=True)
    
    def _checkpoint_path(self, stage: Stage) -> str:
        return os.path.join(self.checkpoint_dir, f"stage_{stage.value}.json")
    
    def _done_path(self, stage: Stage) -> str:
        return os.path.join(self.checkpoint_dir, f"stage_{stage.value}.done")
    
    def start_stage(self, stage: Stage, metadata: Optional[Dict[str, Any]] = None) -> None:
        """
        Mark a stage as started.
        Creates checkpoint file with start time.
        """
        checkpoint = StageCheckpoint(
            stage=stage.value,
            started_at=datetime.utcnow().isoformat() + "Z",
            metadata=metadata or {},
        )
        
        # Remove .done file if exists (stage is being re-run)
        done_path = self._done_path(stage)
        if os.path.exists(done_path):
            os.remove(done_path)
        
        # Write checkpoint
        self._write_checkpoint(stage, checkpoint)
    
    def complete_stage(self, stage: Stage, metadata: Optional[Dict[str, Any]] = None) -> None:
        """
        Mark a stage as completed.
        Creates both .done marker and updated checkpoint.
        """
        checkpoint = StageCheckpoint(
            stage=stage.value,
            started_at=self._get_start_time(stage),
            completed_at=datetime.utcnow().isoformat() + "Z",
            metadata=metadata or {},
        )
        
        # Write checkpoint
        self._write_checkpoint(stage, checkpoint)
        
        # Create .done marker
        with open(self._done_path(stage), "w", encoding="utf-8") as f:
            f.write(datetime.utcnow().isoformat() + "Z")
    
    def fail_stage(self, stage: Stage, error: str, metadata: Optional[Dict[str, Any]] = None) -> None:
        """
        Mark a stage as failed.
        Stores error information for debugging.
        """
        checkpoint = StageCheckpoint(
            stage=stage.value,
            started_at=self._get_start_time(stage),
            completed_at=datetime.utcnow().isoformat() + "Z",
            error=error,
            metadata=metadata or {},
        )
        
        # Write checkpoint with error
        self._write_checkpoint(stage, checkpoint)
    
    def is_stage_complete(self, stage: Stage) -> bool:
        """Check if a stage is complete (has .done file)."""
        return os.path.exists(self._done_path(stage))
    
    def get_stage_status(self, stage: Stage) -> Dict[str, Any]:
        """Get the status of a specific stage."""
        checkpoint_path = self._checkpoint_path(stage)
        
        if not os.path.exists(checkpoint_path):
            return {
                "exists": False,
                "complete": False,
                "stage": stage.value,
            }
        
        try:
            with open(checkpoint_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            
            return {
                "exists": True,
                "complete": self.is_stage_complete(stage),
                "stage": data.get("stage"),
                "started_at": data.get("started_at"),
                "completed_at": data.get("completed_at"),
                "error": data.get("error"),
                "retry_count": data.get("retry_count", 0),
                "metadata": data.get("metadata", {}),
            }
        except Exception as e:
            return {
                "exists": True,
                "complete": False,
                "error": str(e),
                "stage": stage.value,
            }
    
    def get_all_status(self) -> Dict[str, Any]:
        """Get status of all pipeline stages."""
        return {
            "paper_dir": self.paper_dir,
            "stages": {
                stage.value: self.get_stage_status(stage)
                for stage in Stage
            },
            "current_state": self._get_current_state(),
        }
    
    def _get_current_state(self) -> str:
        """Determine the current pipeline state."""
        for stage in Stage:
            if not self.is_stage_complete(stage):
                return stage.value
        return "complete"
    
    def _get_start_time(self, stage: Stage) -> Optional[str]:
        """Get the start time of a stage."""
        status = self.get_stage_status(stage)
        return status.get("started_at")
    
    def _write_checkpoint(self, stage: Stage, checkpoint: StageCheckpoint) -> None:
        """Write checkpoint data to file."""
        path = self._checkpoint_path(stage)
        
        # Read existing to preserve retry count
        existing = {}
        if os.path.exists(path):
            try:
                with open(path, "r", encoding="utf-8") as f:
                    existing = json.load(f)
            except Exception:
                pass
        
        data = {
            "stage": checkpoint.stage,
            "started_at": checkpoint.started_at or existing.get("started_at"),
            "completed_at": checkpoint.completed_at,
            "error": checkpoint.error,
            "retry_count": existing.get("retry_count", 0) + 1 if checkpoint.error else existing.get("retry_count", 0),
            "metadata": {**existing.get("metadata", {}), **checkpoint.metadata},
        }
        
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def reset_stage(self, stage: Stage) -> None:
        """Reset a stage, removing its checkpoint and .done file."""
        checkpoint_path = self._checkpoint_path(stage)
        done_path = self._done_path(stage)
        
        if os.path.exists(checkpoint_path):
            os.remove(checkpoint_path)
        if os.path.exists(done_path):
            os.remove(done_path)
    
    def reset_all(self) -> None:
        """Reset all stages."""
        for stage in Stage:
            self.reset_stage(stage)
    
    def get_or_run_stage(
        self, 
        stage: Stage, 
        run_fn: callable,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> Any:
        """
        Run a stage if not complete, otherwise skip.
        
        This is the main entry point for idempotent stage execution.
        
        Args:
            stage: The stage to run
            run_fn: Function to execute if stage not complete
            metadata: Optional metadata to store with checkpoint
            
        Returns:
            Result of run_fn or None if stage was already complete
        """
        if self.is_stage_complete(stage):
            return None
        
        self.start_stage(stage, metadata)
        
        try:
            result = run_fn()
            self.complete_stage(stage, metadata)
            return result
        except Exception as e:
            self.fail_stage(stage, str(e), metadata)
            raise


def create_checkpoint(paper_dir: str) -> PipelineCheckpoint:
    """Factory function to create a PipelineCheckpoint."""
    return PipelineCheckpoint(paper_dir)
