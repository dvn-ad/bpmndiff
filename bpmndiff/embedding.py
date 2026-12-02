"""SBERT-based embedding similarity for element alignment.

Provides a lightweight semantic similarity scorer using Sentence-Transformers
(SBERT).  Falls back gracefully when ``sentence-transformers`` is not
installed so the prototype stays portable.

The embedding matcher sits between lexical matching (Level 2) and LLM
adjudication (Level 4) in the alignment pipeline:

    Exact → Lexical → Embedding → LLM Fallback

Pairs with embedding similarity in the ambiguous range are forwarded to the
LLM for final adjudication.
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional


@dataclass
class EmbeddingConfig:
    """Configuration for the SBERT embedding matcher."""

    model_name: str = "all-MiniLM-L6-v2"
    """Sentence-Transformers model identifier."""

    similarity_threshold: float = 0.45
    """Minimum cosine similarity to consider two labels a match."""

    synonym_threshold: float = 0.72
    """Above this similarity, labels are treated as synonyms without LLM."""

    llm_fallback_low: float = 0.40
    """Below this, embedding is too weak; mark as unmatched if no LLM."""

    llm_fallback_high: float = 0.70
    """Above this, accept embedding result without LLM."""

    batch_size: int = 32
    """Number of texts to encode in one batch."""

    cache_dir: str | None = None
    """Directory for caching downloaded models.  If not set, defaults to
    ``$HF_HOME`` or ``~/.cache/huggingface``.  Must be writable."""


try:
    from sentence_transformers import SentenceTransformer
    import numpy as np

    _SBERT_AVAILABLE = True
except ImportError:  # pragma: no cover - optional dependency
    SentenceTransformer = None  # type: ignore[assignment,misc]
    np = None  # type: ignore[assignment,misc]
    _SBERT_AVAILABLE = False


class EmbeddingMatcher:
    """SBERT-based semantic similarity matcher.

    Encodes labels with a Sentence-Transformer and computes cosine
    similarity between label pairs.  Results are cached per unique label
    to avoid re-encoding the same text.
    """

    def __init__(self, config: EmbeddingConfig | None = None) -> None:
        self.config = config or EmbeddingConfig()
        self._model: Optional[SentenceTransformer] = None
        self._embedding_cache: dict[str, "np.ndarray"] = {}

    # ------------------------------------------------------------------
    # Availability
    # ------------------------------------------------------------------
    @property
    def available(self) -> bool:
        """Return ``True`` if sentence-transformers is installed."""
        return _SBERT_AVAILABLE

    # ------------------------------------------------------------------
    # Model loading
    # ------------------------------------------------------------------
    def _load_model(self) -> SentenceTransformer:
        if self._model is None:
            if not _SBERT_AVAILABLE:
                raise ImportError(
                    "sentence-transformers is not installed. "
                    "Install with: pip install sentence-transformers"
                )
            if self.config.cache_dir:
                os.environ["HF_HOME"] = self.config.cache_dir
            self._model = SentenceTransformer(self.config.model_name)
        return self._model

    # ------------------------------------------------------------------
    # Encoding
    # ------------------------------------------------------------------
    def _encode(self, text: str) -> "np.ndarray":
        """Encode a single label, using the cache when possible."""
        if text in self._embedding_cache:
            return self._embedding_cache[text]
        model = self._load_model()
        embedding = model.encode(text, convert_to_numpy=True)
        self._embedding_cache[text] = embedding
        return embedding

    def _encode_batch(self, texts: list[str]) -> "np.ndarray":
        """Encode multiple labels efficiently in one batch."""
        model = self._load_model()
        # Encode only uncached texts
        uncached = [t for t in texts if t not in self._embedding_cache]
        if uncached:
            embeddings = model.encode(uncached, convert_to_numpy=True, batch_size=self.config.batch_size)
            for text, emb in zip(uncached, embeddings):
                self._embedding_cache[text] = emb
        # Return in original order
        return np.stack([self._embedding_cache[t] for t in texts])

    # ------------------------------------------------------------------
    # Similarity
    # ------------------------------------------------------------------
    def similarity(self, a: str, b: str) -> float:
        """Compute cosine similarity between two labels using SBERT."""
        if not a or not b:
            return 0.0
        if a == b:
            return 1.0
        try:
            import numpy as np
            emb_a = self._encode(a)
            emb_b = self._encode(b)
            dot = float(np.dot(emb_a, emb_b))
            norm_a = float(np.linalg.norm(emb_a))
            norm_b = float(np.linalg.norm(emb_b))
            if norm_a == 0.0 or norm_b == 0.0:
                return 0.0
            return dot / (norm_a * norm_b)
        except Exception:
            return 0.0

    def batch_similarity(self, pairs: list[tuple[str, str]]) -> list[float]:
        """Compute cosine similarities for multiple label pairs efficiently."""
        if not pairs:
            return []
        if not self.available:
            return [0.0] * len(pairs)
        try:
            import numpy as np
            texts_a = [p[0] for p in pairs]
            texts_b = [p[1] for p in pairs]
            emb_a = self._encode_batch(texts_a)
            emb_b = self._encode_batch(texts_b)
            # Row-normalise
            norms_a = np.linalg.norm(emb_a, axis=1, keepdims=True)
            norms_b = np.linalg.norm(emb_b, axis=1, keepdims=True)
            norms_a = np.where(norms_a == 0, 1.0, norms_a)
            norms_b = np.where(norms_b == 0, 1.0, norms_b)
            emb_a_norm = emb_a / norms_a
            emb_b_norm = emb_b / norms_b
            similarities = np.sum(emb_a_norm * emb_b_norm, axis=1)
            return [float(s) for s in similarities]
        except Exception:
            return [0.0] * len(pairs)
