from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Dict, List, Tuple
import numpy as np

from sentence_transformers import SentenceTransformer


@dataclass
class RankedPaper:
    score: float
    meta: Dict[str, Any]


class SemanticRanker:
    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2") -> None:
        self.model = SentenceTransformer(model_name)

    def _embed(self, texts: List[str]) -> np.ndarray:
        emb = self.model.encode(
            texts,
            batch_size=32,
            show_progress_bar=False,
            normalize_embeddings=True,
        )
        return np.asarray(emb, dtype=np.float32)

    def rank(self, query: str, papers: List[Dict[str, Any]], top_k: int) -> List[RankedPaper]:
        if not papers:
            return []

        q = query.strip()
        if not q:
            return []

        docs = []
        for p in papers:
            title = (p.get("title") or "").strip()
            summary = (p.get("summary") or "").strip()
            doc = f"TITLE: {title}\nABSTRACT: {summary}"
            docs.append(doc)

        q_emb = self._embed([q])[0]
        d_emb = self._embed(docs)

        scores = d_emb @ q_emb  # cosine because embeddings are normalized
        order = np.argsort(-scores)

        out: List[RankedPaper] = []
        for i in order[: max(1, top_k)]:
            out.append(RankedPaper(score=float(scores[i]), meta=papers[int(i)]))
        return out
