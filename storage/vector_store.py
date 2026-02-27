"""
Semantic Retrieval & Search Module

Implements:
- Embeddings layer
- Vector storage
- Semantic ranking
- Deduplication
- Recency prioritization
"""

from __future__ import annotations

import os
import json
import hashlib
from typing import Any, Dict, List, Optional, Tuple
from dataclasses import dataclass, field
from datetime import datetime

import numpy as np


@dataclass
class Document:
    """A document in the vector store."""
    id: str
    paper_id: str
    content: str
    embedding: Optional[List[float]] = None
    metadata: Dict[str, Any] = field(default_factory=dict)
    created_at: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")


@dataclass
class SearchResult:
    """A search result with score."""
    paper_id: str
    content: str
    score: float
    metadata: Dict[str, Any] = field(default_factory=dict)


class VectorStore:
    """
    Vector store for semantic search.
    
    Uses sentence-transformers for embeddings.
    """
    
    def __init__(self, storage_dir: str = "data/vectors"):
        self.storage_dir = storage_dir
        self.documents: Dict[str, Document] = {}
        self.embeddings: Optional[Any] = None
        self._load()
    
    def _load(self) -> None:
        """Load existing documents."""
        index_path = os.path.join(self.storage_dir, "index.json")
        if os.path.exists(index_path):
            try:
                with open(index_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    for doc_data in data.get("documents", []):
                        doc = Document(**doc_data)
                        self.documents[doc.id] = doc
            except Exception:
                pass
    
    def _save(self) -> None:
        """Save documents to disk."""
        os.makedirs(self.storage_dir, exist_ok=True)
        
        data = {
            "documents": [
                {
                    "id": d.id,
                    "paper_id": d.paper_id,
                    "content": d.content,
                    "metadata": d.metadata,
                    "created_at": d.created_at,
                }
                for d in self.documents.values()
            ]
        }
        
        index_path = os.path.join(self.storage_dir, "index.json")
        with open(index_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def _get_embeddings_model(self):
        """Lazy load embeddings model."""
        if self.embeddings is None:
            from sentence_transformers import SentenceTransformer
            self.embeddings = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
        return self.embeddings
    
    def add_document(self, doc: Document) -> None:
        """Add a document to the store."""
        self.documents[doc.id] = doc
        self._save()
    
    def add_paper(self, paper_id: str, content: str, metadata: Optional[Dict] = None) -> str:
        """Add a paper's content to the store."""
        # Create chunks from content
        chunks = self._chunk_text(content, chunk_size=500)
        
        for i, chunk in enumerate(chunks):
            doc_id = f"{paper_id}_chunk_{i}"
            doc = Document(
                id=doc_id,
                paper_id=paper_id,
                content=chunk,
                metadata=metadata or {},
            )
            self.add_document(doc)
        
        return f"Added {len(chunks)} chunks for paper {paper_id}"
    
    def _chunk_text(self, text: str, chunk_size: int = 500) -> List[str]:
        """Split text into chunks."""
        words = text.split()
        chunks = []
        current = []
        current_size = 0
        
        for word in words:
            current_size += len(word) + 1
            if current_size > chunk_size:
                chunks.append(" ".join(current))
                current = [word]
                current_size = len(word)
            else:
                current.append(word)
        
        if current:
            chunks.append(" ".join(current))
        
        return chunks
    
    def _embed_texts(self, texts: List[str]) -> np.ndarray:
        """Get embeddings for texts."""
        model = self._get_embeddings_model()
        return model.encode(texts, convert_to_numpy=True, normalize_embeddings=True)
    
    def search(
        self,
        query: str,
        top_k: int = 5,
        recency_boost: float = 0.1,
    ) -> List[SearchResult]:
        """Search for documents matching query."""
        if not self.documents:
            return []
        
        # Get query embedding
        query_emb = self._embed_texts([query])[0]
        
        # Get document embeddings
        doc_ids = list(self.documents.keys())
        doc_contents = [self.documents[did].content for did in doc_ids]
        
        if not doc_contents:
            return []
        
        doc_embeddings = self._embed_texts(doc_contents)
        
        # Compute similarities
        similarities = doc_embeddings @ query_emb
        
        # Get top results
        top_indices = np.argsort(-similarities)[:top_k]
        
        results = []
        seen_papers = set()
        
        for idx in top_indices:
            doc = self.documents[doc_ids[idx]]
            score = float(similarities[idx])
            
            # Apply recency boost
            created_at = doc.metadata.get("created_at", "")
            if created_at:
                try:
                    dt = datetime.fromisoformat(created_at.replace("Z", "+00:00"))
                    days_old = (datetime.now() - dt.replace(tzinfo=None)).days
                    # Boost more recent papers
                    recency_boost_value = recency_boost * max(0, (365 - days_old) / 365)
                    score += recency_boost_value
                except Exception:
                    pass
            
            # Deduplicate by paper_id
            if doc.paper_id not in seen_papers or len(seen_papers) < top_k:
                results.append(SearchResult(
                    paper_id=doc.paper_id,
                    content=doc.content[:500],
                    score=score,
                    metadata=doc.metadata,
                ))
                seen_papers.add(doc.paper_id)
        
        return results[:top_k]
    
    def get_papers(self) -> List[str]:
        """Get all unique paper IDs."""
        return list(set(doc.paper_id for doc in self.documents.values()))
    
    def delete_paper(self, paper_id: str) -> int:
        """Delete all chunks for a paper."""
        to_delete = [did for did, doc in self.documents.items() if doc.paper_id == paper_id]
        for did in to_delete:
            del self.documents[did]
        
        if to_delete:
            self._save()
        
        return len(to_delete)


def create_vector_store(storage_dir: str = "data/vectors") -> VectorStore:
    """Factory function to create a VectorStore."""
    return VectorStore(storage_dir)
