"""
Tests for validators module
"""

import os
import json
import tempfile
import pytest

from utils.validators import (
    validate_paper_folder,
    validate_json_schema,
    validate_pages_json,
    validate_assistant_json,
    get_stage_status,
    is_stage_complete,
    get_next_stage,
    Stage,
)


@pytest.fixture
def temp_paper_dir():
    """Create a temporary paper directory."""
    with tempfile.TemporaryDirectory() as tmpdir:
        yield tmpdir


def test_validate_paper_folder_empty(temp_paper_dir):
    """Test validation on empty folder."""
    result = validate_paper_folder(temp_paper_dir)
    assert result.is_valid is False
    assert len(result.errors) > 0


def test_validate_paper_folder_with_files(temp_paper_dir):
    """Test validation with required files."""
    # Create required files
    with open(os.path.join(temp_paper_dir, "meta.json"), "w") as f:
        json.dump({"title": "Test"}, f)
    with open(os.path.join(temp_paper_dir, "paper.pdf"), "wb") as f:
        f.write(b"fake pdf")
    with open(os.path.join(temp_paper_dir, "pages.json"), "w") as f:
        json.dump([{"page_number": 1, "text": "test"}], f)
    with open(os.path.join(temp_paper_dir, "assistant.json"), "w") as f:
        json.dump({"paper_title": "Test", "problem": "test", "method": "test", "results": "test", "limitations": "test"}, f)
    
    result = validate_paper_folder(temp_paper_dir, Stage.ASSISTANT)
    assert result.is_valid is True


def test_validate_json_schema(temp_paper_dir):
    """Test JSON schema validation."""
    json_path = os.path.join(temp_paper_dir, "test.json")
    
    # Valid JSON
    with open(json_path, "w") as f:
        json.dump({"key1": "value1", "key2": "value2"}, f)
    
    result = validate_json_schema(json_path, ["key1"])
    assert result.is_valid is True
    
    # Missing key
    result = validate_json_schema(json_path, ["key1", "missing_key"])
    assert result.is_valid is False


def test_validate_pages_json(temp_paper_dir):
    """Test pages.json validation."""
    pages_path = os.path.join(temp_paper_dir, "pages.json")
    
    # Valid pages
    with open(pages_path, "w") as f:
        json.dump([
            {"page_number": 1, "text": "Test content"},
            {"page_number": 2, "text": "More content"},
        ], f)
    
    result = validate_pages_json(temp_paper_dir)
    assert result.is_valid is True


def test_get_stage_status(temp_paper_dir):
    """Test stage status detection."""
    status = get_stage_status(temp_paper_dir)
    assert "download" in status
    assert "parse" in status
    assert "assistant" in status


def test_is_stage_complete(temp_paper_dir):
    """Test stage completion check."""
    assert is_stage_complete(temp_paper_dir, Stage.DOWNLOAD) is False
    
    # Create meta.json
    with open(os.path.join(temp_paper_dir, "meta.json"), "w") as f:
        json.dump({}, f)
    
    # Still not complete
    assert is_stage_complete(temp_paper_dir, Stage.DOWNLOAD) is False


def test_get_next_stage(temp_paper_dir):
    """Test next stage detection."""
    next_stage = get_next_stage(temp_paper_dir)
    assert next_stage == Stage.DOWNLOAD
