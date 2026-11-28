"""Lightweight local TF-IDF retrieval. Swap for FAISS/Chroma/Qdrant at scale."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from app.core.database import get_knowledge
from app.core.config import TOP_K

def retrieve(query: str, top_k: int = TOP_K):
    rows = get_knowledge()
    if not rows:
        return []
    corpus = [r["content"] for r in rows]
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    matrix = vectorizer.fit_transform(corpus + [query])
    scores = cosine_similarity(matrix[-1], matrix[:-1]).flatten()
    ranked = scores.argsort()[::-1][:top_k]
    return [{"source": rows[i]["source"], "content": corpus[i],
             "score": round(float(scores[i]), 4)} for i in ranked if scores[i] > 0]
