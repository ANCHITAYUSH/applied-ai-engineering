from functools import lru_cache
from sentence_transformers import SentenceTransformer

import numpy as np

MODEL_NAME = (
    "sentence-transformers/all-MiniLM-L6-v2"
)

# Caching model to reuse the same loaded model and reduces subsequent calls
@lru_cache(maxsize=1)
def load_model() -> SentenceTransformer:

    return SentenceTransformer(
        MODEL_NAME,
        device="cpu"
    )

def encode_texts(
        texts: list[str]
    ) -> np.ndarray:

    model = load_model()

    return model.encode(
        texts,
        normalize_embeddings=True,
        convert_to_numpy=True
    )

def encode_query(query: str) -> np.ndarray:

    return encode_texts([query])[0]




