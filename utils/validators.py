"""
Paper Folder Validation System

Enforces strict paper folder contract:
- meta.json (required)
- pages.json (required)
- assistant.json (required after extraction)
- report.json (required after report generation)
- error.json (created when failure occurs)
- assets/ (figures, tables)

Provides schema validation and stage validation.
"""

from __future__ import annotations

import os
import json
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple
from enum import Enum
from datetime import datetime


class Stage(Enum):
    """Pipeline stages that can be validated."""
    DOWNLOAD = "download"
    PARSE = "parse"
    ASSISTANT = "assistant"
    REPORT = "report"


@dataclass
class ValidationError:
    """Represents a single validation error."""
    stage: str
    error_type: str
    message: str
    file_path: Optional[str] = None
    details: Optional[Dict[str, Any]] = None


@dataclass
class ValidationResult:
    """Result of validation check."""
    is_valid: bool
    errors: List[ValidationError] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    validated_at: Optional[str] = None

    def add_error(self, error: ValidationError) -> None:
        self.errors.append(error)
        self.is_valid = False

    def add_warning(self, warning: str) -> None:
        self.warnings.append(warning)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "is_valid": self.is_valid,
            "errors": [
                {
                    "stage": e.stage,
                    "error_type": e.error_type,
                    "message": e.message,
                    "file_path": e.file_path,
                    "details": e.details,
                }
                for e in self.errors
            ],
            "warnings": self.warnings,
            "validated_at": self.validated_at,
        }


# Required files for each stage
STAGE_REQUIREMENTS: Dict[Stage, Dict[str, Any]] = {
    Stage.DOWNLOAD: {
        "required_files": ["meta.json", "paper.pdf"],
        "optional_files": [],
    },
    Stage.PARSE: {
        "required_files": ["meta.json", "paper.pdf", "pages.json", "raw.txt", "sections.json"],
        "optional_files": [],
    },
    Stage.ASSISTANT: {
        "required_files": ["meta.json", "paper.pdf", "pages.json", "assistant.json"],
        "optional_files": ["raw.txt", "sections.json"],
    },
    Stage.REPORT: {
        "required_files": ["meta.json", "paper.pdf", "pages.json", "assistant.json", "reports"],
        "optional_files": ["error.json"],
    },
}


def validate_paper_folder(paper_dir: str, stage: Optional[Stage] = None) -> ValidationResult:
    """
    Validate paper folder structure.
    
    Args:
        paper_dir: Path to paper folder
        stage: Optional stage to validate for
        
    Returns:
        ValidationResult with any errors found
    """
    result = ValidationResult(is_valid=True)
    result.validated_at = datetime.utcnow().isoformat() + "Z"
    
    # Check folder exists
    if not os.path.isdir(paper_dir):
        result.add_error(ValidationError(
            stage="overall",
            error_type="missing_folder",
            message=f"Paper folder does not exist: {paper_dir}",
        ))
        return result
    
    # Determine what to validate
    if stage is None:
        # Full validation - check all known stages
        stages_to_check = list(Stage)
    else:
        stages_to_check = [stage]
    
    # Get the most demanding stage (highest stage)
    max_stage_idx = max(stages_to_check, key=lambda s: s.value).value
    requirements = STAGE_REQUIREMENTS.get(Stage(max_stage_idx), {})
    required_files = requirements.get("required_files", [])
    optional_files = requirements.get("optional_files", [])
    
    # Check required files
    for fname in required_files:
        fpath = os.path.join(paper_dir, fname)
        if not os.path.exists(fpath):
            result.add_error(ValidationError(
                stage="overall",
                error_type="missing_file",
                message=f"Required file missing: {fname}",
                file_path=fpath,
            ))
    
    # Check optional files and add warnings if missing
    for fname in optional_files:
        fpath = os.path.join(paper_dir, fname)
        if not os.path.exists(fpath):
            result.add_warning(f"Optional file missing: {fname}")
    
    return result


def validate_json_schema(
    file_path: str,
    required_keys: List[str],
    allowed_types: Optional[Dict[str, type]] = None,
) -> ValidationResult:
    """
    Validate JSON file has required keys and correct types.
    
    Args:
        file_path: Path to JSON file
        required_keys: List of required key names
        allowed_types: Optional dict of key -> expected type
        
    Returns:
        ValidationResult
    """
    result = ValidationResult(is_valid=True)
    result.validated_at = datetime.utcnow().isoformat() + "Z"
    
    if not os.path.exists(file_path):
        result.add_error(ValidationError(
            stage="schema",
            error_type="missing_file",
            message=f"JSON file not found: {file_path}",
            file_path=file_path,
        ))
        return result
    
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        result.add_error(ValidationError(
            stage="schema",
            error_type="invalid_json",
            message=f"Invalid JSON: {str(e)}",
            file_path=file_path,
            details={"line": getattr(e, 'lineno', None), "col": getattr(e, 'colno', None)},
        ))
        return result
    except Exception as e:
        result.add_error(ValidationError(
            stage="schema",
            error_type="read_error",
            message=f"Error reading file: {str(e)}",
            file_path=file_path,
        ))
        return result
    
    # Check required keys
    if not isinstance(data, dict):
        result.add_error(ValidationError(
            stage="schema",
            error_type="invalid_type",
            message=f"Expected object, got {type(data).__name__}",
            file_path=file_path,
        ))
        return result
    
    for key in required_keys:
        if key not in data:
            result.add_error(ValidationError(
                stage="schema",
                error_type="missing_key",
                message=f"Missing required key: {key}",
                file_path=file_path,
                details={"key": key},
            ))
    
    # Check types if provided
    if allowed_types:
        for key, expected_type in allowed_types.items():
            if key in data and not isinstance(data[key], expected_type):
                result.add_error(ValidationError(
                    stage="schema",
                    error_type="invalid_type",
                    message=f"Key '{key}' should be {expected_type.__name__}, got {type(data[key]).__name__}",
                    file_path=file_path,
                    details={"key": key, "expected": expected_type.__name__, "got": type(data[key]).__name__},
                ))
    
    return result


def validate_pages_json(paper_dir: str) -> ValidationResult:
    """
    Validate pages.json has required structure.
    
    Required fields per page:
    - page_number (int)
    - text (str)
    Optional:
    - chunked_text (str)
    - section_hint (str)
    - extraction_confidence (float)
    """
    result = ValidationResult(is_valid=True)
    result.validated_at = datetime.utcnow().isoformat() + "Z"
    
    pages_path = os.path.join(paper_dir, "pages.json")
    
    if not os.path.exists(pages_path):
        result.add_error(ValidationError(
            stage="parse",
            error_type="missing_file",
            message="pages.json not found",
            file_path=pages_path,
        ))
        return result
    
    # Validate JSON first
    json_result = validate_json_schema(
        pages_path,
        required_keys=[],  # pages.json is an array
    )
    if not json_result.is_valid:
        return json_result
    
    # Load and validate structure
    try:
        with open(pages_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        result.add_error(ValidationError(
            stage="parse",
            error_type="read_error",
            message=f"Error reading pages.json: {str(e)}",
            file_path=pages_path,
        ))
        return result
    
    # Support both array and dict formats
    if isinstance(data, dict):
        pages = data.get("pages", [])
    elif isinstance(data, list):
        pages = data
    else:
        result.add_error(ValidationError(
            stage="parse",
            error_type="invalid_type",
            message="pages.json should be an array or object with 'pages' key",
            file_path=pages_path,
        ))
        return result
    
    if not pages:
        result.add_warning("pages.json is empty")
        return result
    
    # Validate each page
    for i, page in enumerate(pages):
        if not isinstance(page, dict):
            result.add_error(ValidationError(
                stage="parse",
                error_type="invalid_page",
                message=f"Page {i} is not an object",
                file_path=pages_path,
                details={"index": i},
            ))
            continue
        
        # Check required fields
        if "page_number" not in page:
            result.add_error(ValidationError(
                stage="parse",
                error_type="missing_field",
                message=f"Page {i} missing page_number",
                file_path=pages_path,
                details={"index": i},
            ))
        
        if "text" not in page:
            result.add_error(ValidationError(
                stage="parse",
                error_type="missing_field",
                message=f"Page {i} missing text",
                file_path=pages_path,
                details={"index": i},
            ))
        elif not page.get("text", "").strip():
            result.add_warning(f"Page {i+1} has empty text")
    
    return result


def validate_assistant_json(paper_dir: str) -> ValidationResult:
    """
    Validate assistant.json has required fields.
    
    Required keys for structured assistant:
    - paper_title
    - tl_dr (list of 5 bullets) - NEW
    - problem
    - method
    - results
    - assumptions - NEW
    - limitations
    - failure_modes - NEW
    - glossary - NEW (dict term->meaning)
    - key_quotes - NEW (list with page refs)
    - provenance - NEW (chunk refs)
    - metadata
    """
    # Extended requirements for Phase 3
    required_keys = [
        "paper_title",
        "problem", 
        "method",
        "results",
        "limitations",
    ]
    
    # Keys that should be lists
    list_keys = ["tl_dr", "assumptions", "failure_modes", "key_quotes"]
    
    # Keys that should be dicts
    dict_keys = ["glossary", "metadata", "provenance"]
    
    assistant_path = os.path.join(paper_dir, "assistant.json")
    
    if not os.path.exists(assistant_path):
        result = ValidationResult(is_valid=False)
        result.validated_at = datetime.utcnow().isoformat() + "Z"
        result.add_error(ValidationError(
            stage="assistant",
            error_type="missing_file",
            message="assistant.json not found",
            file_path=assistant_path,
        ))
        return result
    
    # Build allowed_types
    allowed_types: Dict[str, type] = {}
    for key in list_keys:
        allowed_types[key] = list
    for key in dict_keys:
        allowed_types[key] = dict
    
    return validate_json_schema(assistant_path, required_keys, allowed_types)


def get_stage_status(paper_dir: str) -> Dict[str, Any]:
    """
    Get the current status of all pipeline stages for a paper.
    
    Returns dict with stage names and completion status.
    """
    status: Dict[str, Any] = {}
    
    # Download stage
    has_meta = os.path.exists(os.path.join(paper_dir, "meta.json"))
    has_pdf = os.path.exists(os.path.join(paper_dir, "paper.pdf"))
    status["download"] = {
        "complete": has_meta and has_pdf,
        "files": {"meta.json": has_meta, "paper.pdf": has_pdf},
    }
    
    # Parse stage
    has_pages = os.path.exists(os.path.join(paper_dir, "pages.json"))
    has_raw = os.path.exists(os.path.join(paper_dir, "raw.txt"))
    has_sections = os.path.exists(os.path.join(paper_dir, "sections.json"))
    status["parse"] = {
        "complete": has_meta and has_pdf and has_pages and has_raw and has_sections,
        "files": {
            "meta.json": has_meta, 
            "paper.pdf": has_pdf,
            "pages.json": has_pages,
            "raw.txt": has_raw,
            "sections.json": has_sections,
        },
    }
    
    # Assistant stage
    has_assistant = os.path.exists(os.path.join(paper_dir, "assistant.json"))
    status["assistant"] = {
        "complete": has_assistant,
        "files": {"assistant.json": has_assistant},
    }
    
    # Report stage
    reports_dir = os.path.join(paper_dir, "reports")
    has_reports = os.path.isdir(reports_dir)
    status["report"] = {
        "complete": has_reports,
        "files": {"reports/": has_reports},
    }
    
    # Error status
    has_error = os.path.exists(os.path.join(paper_dir, "error.json"))
    status["has_error"] = has_error
    
    return status


def is_stage_complete(paper_dir: str, stage: Stage) -> bool:
    """Check if a specific stage is complete."""
    stage_status = get_stage_status(paper_dir)
    return stage_status.get(stage.value, {}).get("complete", False)


def get_next_stage(paper_dir: str) -> Optional[Stage]:
    """Determine the next incomplete stage."""
    for stage in Stage:
        if not is_stage_complete(paper_dir, stage):
            return stage
    return None
