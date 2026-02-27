# Research AI - Local Run Instructions

## Prerequisites

1. **Python 3.11+**
2. **Ollama** installed and running with Mistral model
3. **Tesseract OCR** (optional, for scanned PDFs)

## Installation

```bash
# Clone and navigate to project
cd research_ai

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install Tesseract OCR (Linux)
sudo apt-get install tesseract-ocr

# Install Tesseract OCR (macOS)
brew install tesseract

# Install Tesseract OCR (Windows)
# Download from: https://github.com/UB-Mannheim/tesseract/wiki
```

## Running Ollama

```bash
# Start Ollama
ollama serve

# In another terminal, pull Mistral
ollama pull mistral
```

## Running the Web UI

```bash
# Run Streamlit UI
python main.py
# Opens at http://localhost:8501
```

## Running the FastAPI Backend

```bash
# Run API server
python -m uvicorn api.main:app --reload --port 8000

# API documentation at http://localhost:8000/docs
```

## Running Tests

```bash
# Install test dependencies
pip install pytest pytest-cov

# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_validators.py -v
```

## Docker Deployment

```bash
# Build Docker image
docker build -t research-ai-backend .

# Run container
docker run -p 8000:8000 -v $(pwd)/data:/app/data research-ai-backend
```

## Lightning AI Deployment

```bash
# Install Lightning
pip install lightning

# Deploy to Lightning AI
lightning deploy lightning_app.py --cloud

# Or run locally
lightning run app lightning_app.py
```

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `API_KEY` | "" | API key for authentication |
| `PAPERS_DIR` | data/papers | Papers storage directory |
| `VECTORS_DIR` | data/vectors | Vector store directory |
| `API_HOST` | 0.0.0.0 | API host |
| `API_PORT` | 8000 | API port |
| `OLLAMA_BASE_URL` | http://127.0.0.1:11434 | Ollama URL |
| `OLLAMA_TIMEOUT` | 300 | Ollama timeout (seconds) |

## API Usage

```python
import requests

# Search papers
response = requests.post("http://localhost:8000/search", json={
    "query": "machine learning",
    "top_k": 5
})
print(response.json())

# Upload paper
response = requests.post("http://localhost:8000/paper/upload", json={
    "paper_id": "paper_001",
    "title": "My Paper"
}, headers={"X-API-Key": "your-api-key"})

# Get paper status
response = requests.get("http://localhost:8000/paper/paper_001/status")
print(response.json())
```
