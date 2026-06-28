"""
Task 6: RAG Pipeline using TF-IDF similarity (no external model downloads needed).

The RAGPipeline class:
  - Ingests the four company knowledge-base documents.
  - Splits documents into overlapping chunks.
  - Uses TF-IDF cosine similarity for retrieval (works offline).
  - Exposes retrieve(query) which returns the most relevant passages.
"""

from typing import List
from knowledge_base import ALL_DOCUMENTS

# Simple TF-IDF implementation using sklearn (already available)
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


CHUNK_SIZE    = 400
CHUNK_OVERLAP = 80
TOP_K         = 3


def split_text(text: str, chunk_size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> List[str]:
    chunks = []
    start  = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end].strip())
        start += chunk_size - overlap
    return [c for c in chunks if len(c) > 30]


class RAGPipeline:
    """
    Lightweight RAG pipeline using TF-IDF for vector search.
    Runs fully offline — no API or model download required.
    """

    def __init__(self):
        self.chunks    = []
        self.sources   = []
        self.vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
        self._ingest_documents()

    def _ingest_documents(self):
        for doc_name, doc_text in ALL_DOCUMENTS.items():
            for chunk in split_text(doc_text):
                self.chunks.append(chunk)
                self.sources.append(doc_name)

        self.tfidf_matrix = self.vectorizer.fit_transform(self.chunks)
        print(f"[RAG] Ingested {len(self.chunks)} chunks from {len(ALL_DOCUMENTS)} documents.")

    def retrieve(self, query: str, top_k: int = TOP_K) -> str:
        query_vec = self.vectorizer.transform([query])
        scores    = cosine_similarity(query_vec, self.tfidf_matrix).flatten()
        top_idx   = np.argsort(scores)[::-1][:top_k]

        passages = []
        for idx in top_idx:
            if scores[idx] > 0:
                passages.append(f"[Source: {self.sources[idx]}]\n{self.chunks[idx].strip()}")

        if not passages:
            return "No relevant information found in the knowledge base."
        return "\n\n---\n\n".join(passages)
