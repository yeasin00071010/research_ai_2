"""
Research AI - Lightning AI Deployment

This file is used when deploying to Lightning AI.
Inference runs on Lightning AI, not on the VPS.

Usage:
1. Deploy this to Lightning AI for GPU inference
2. The API calls will route to Lightning AI endpoints
3. Local VPS runs the FastAPI backend for paper management
"""

import lightning as L
import os
import json
from pathlib import Path

from lightning.app.components import PythonServer


class ResearchAIInference(L.LightningWork):
    """Research AI Inference Component for Lightning AI."""
    
    def __init__(self):
        super().__init__()
        self.model = None
        
    def run(self):
        """Run the inference server on Lightning AI."""
        import uvicorn
        from fastapi import FastAPI
        from pydantic import BaseModel
        
        app = FastAPI(title="Research AI - Lightning Inference")
        
        class InferenceRequest(BaseModel):
            prompt: str
            model: str = "mistral:latest"
            temperature: float = 0.2
            max_tokens: int = 1200
            
        @app.post("/inference/generate")
        async def generate(request: InferenceRequest):
            """Generate text using local Ollama on Lightning AI."""
            from extractor.llm_runner import llm_generate_text
            
            config = {
                "provider": "ollama",
                "model": request.model,
                "base_url": os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434"),
                "timeout_sec": int(os.getenv("OLLAMA_TIMEOUT", "300")),
                "enabled": True,
            }
            
            try:
                result = llm_generate_text(config, request.prompt)
                return {"result": result}
            except Exception as e:
                return {"error": str(e)}
        
        @app.post("/inference/generate_json")
        async def generate_json(request: InferenceRequest):
            """Generate JSON using local Ollama on Lightning AI."""
            from extractor.llm_runner import llm_generate_json
            
            config = {
                "provider": "ollama",
                "model": request.model,
                "base_url": os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434"),
                "timeout_sec": int(os.getenv("OLLAMA_TIMEOUT", "300")),
                "enabled": True,
            }
            
            try:
                result = llm_generate_json(config, request.prompt)
                return {"result": result}
            except Exception as e:
                return {"error": str(e)}
        
        @app.get("/health")
        async def health():
            return {"status": "healthy"}
        
        # Run server
        port = int(os.getenv("PORT", "8000"))
        uvicorn.run(app, host="0.0.0.0", port=port)


class ResearchAIBackend(L.LightningWork):
    """Research AI Backend Component."""
    
    def __init__(self):
        super().__init__()
        
    def run(self):
        """Run the backend server."""
        import uvicorn
        from api.main import app
        
        port = int(os.getenv("PORT", "8001"))
        uvicorn.run(app, host="0.0.0.0", port=port)


class ResearchAI(L.LightningFlow):
    """Main Research AI Application."""
    
    def __init__(self):
        super().__init__()
        self.inference = ResearchAIInference()
        self.backend = ResearchAIBackend()
        
    def run(self):
        """Run the application."""
        self.inference.run()
        self.backend.run()
        
    def configure_layout(self):
        """Configure the layout."""
        return [
            {"name": "Inference", "content": self.inference},
            {"name": "Backend", "content": self.backend},
        ]


def main():
    """Main entry point for Lightning AI."""
    app = L.LightningApp(ResearchAI())
    L.run(app)


if __name__ == "__main__":
    main()
