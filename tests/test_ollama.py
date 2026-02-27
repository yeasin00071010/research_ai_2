"""
Tests for Ollama client
"""

import pytest
from unittest.mock import Mock, patch

from extractor.llm_runner import (
    check_ollama_health,
    warmup_ollama,
    ensure_ollama_ready,
    LLMError,
    OllamaNotAvailableError,
    OllamaModelNotFoundError,
)


def test_check_ollama_health_success():
    """Test health check with successful response."""
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "models": [
            {"name": "mistral:latest"},
            {"name": "llama2:7b"},
        ]
    }
    
    with patch("requests.get", return_value=mock_response):
        result = check_ollama_health({
            "base_url": "http://localhost:11434",
            "model": "mistral:latest",
        })
        
        assert result["available"] is True
        assert result["model_available"] is True


def test_check_ollama_health_model_not_found():
    """Test health check when model not found."""
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "models": [
            {"name": "llama2:7b"},
        ]
    }
    
    with patch("requests.get", return_value=mock_response):
        result = check_ollama_health({
            "base_url": "http://localhost:11434",
            "model": "mistral:latest",
        })
        
        assert result["available"] is True
        assert result["model_available"] is False


def test_check_ollama_health_connection_error():
    """Test health check with connection error."""
    import requests
    
    with patch("requests.get", side_effect=requests.exceptions.ConnectionError()):
        result = check_ollama_health({
            "base_url": "http://localhost:11434",
            "model": "mistral:latest",
        })
        
        assert result["available"] is False
        assert "Cannot connect" in result["message"]


def test_warmup_ollama_success():
    """Test warmup with successful response."""
    mock_result = Mock()
    mock_result.text = "Hello! I'm ready."
    
    with patch("extractor.llm_runner._ollama_generate_once", return_value=mock_result):
        result = warmup_ollama({
            "base_url": "http://localhost:11434",
            "model": "mistral:latest",
        })
        
        assert result is True


def test_ensure_ollama_ready_success():
    """Test ensure_ollama_ready with successful setup."""
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "models": [{"name": "mistral:latest"}]
    }
    
    with patch("requests.get", return_value=mock_response):
        with patch("extractor.llm_runner.warmup_ollama", return_value=True):
            result = ensure_ollama_ready({
                "base_url": "http://localhost:11434",
                "model": "mistral:latest",
            }, warmup=False)
            
            assert result["available"] is True
            assert result["model_available"] is True


def test_ensure_ollama_ready_not_available():
    """Test ensure_ollama_ready when Ollama not available."""
    import requests
    
    with patch("requests.get", side_effect=requests.exceptions.ConnectionError()):
        with pytest.raises(OllamaNotAvailableError):
            ensure_ollama_ready({
                "base_url": "http://localhost:11434",
                "model": "mistral:latest",
            })


def test_ensure_ollama_ready_model_not_found():
    """Test ensure_ollama_ready when model not found."""
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "models": [{"name": "llama2:7b"}]
    }
    
    with patch("requests.get", return_value=mock_response):
        with pytest.raises(OllamaModelNotFoundError):
            ensure_ollama_ready({
                "base_url": "http://localhost:11434",
                "model": "mistral:latest",
            })
