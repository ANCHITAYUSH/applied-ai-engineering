import re

from collections import Counter

import numpy as np


class LexicalSearchEngine:

    def __init__(self, documents: list[str]):

        self.documents = documents

        self.vocabulary = sorted({
            word
            for document in documents
            for word in self.tokenize(document)
        })

        self.document_vectors = np.array([
            self.vectorize(document)
            for document in documents
        ])

    def tokenize(self, text: str) -> list[str]:

        return re.findall(
            r"\b\w+\b",
            text.lower()
        )

    def vectorize(self, text: str) -> np.ndarray:

        counts = Counter(self.tokenize(text))

        return np.array([
            counts[word]
            for word in self.vocabulary
        ])

    def search(
        self,
        query: str,
        top_k: int = 3
    ) -> list[dict]:

        if not query.strip() or top_k <= 0:
            return []

        query_vector = self.vectorize(query)

        query_norm = np.linalg.norm(query_vector)

        if query_norm == 0:
            return []

        document_norms = np.linalg.norm(
            self.document_vectors,
            axis=1
        )

        denominator = document_norms * query_norm

        scores = np.divide(
            self.document_vectors @ query_vector,
            denominator,
            out=np.zeros(len(self.documents)),
            where=denominator != 0
        )

        indices = np.argsort(scores)[::-1]

        return [
            {
                "document_id": int(i),
                "document": self.documents[i],
                "score": float(scores[i])
            }
            for i in indices
            if scores[i] > 0
        ][:top_k]