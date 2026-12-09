import numpy as np

from documents import DOCUMENTS
from embeddings import encode_texts, encode_query

class SemanticSearchEngine:

    def __init__(self, documents: list[str]):

        if not documents:
            raise ValueError(
                "Documents cannot be empty"
            )

        self.documents = documents
        self.document_embeddings = encode_texts(
            documents
        )

    def search(
            self,
            query: str,
            top_k: int=3
        ) -> list[dict]:

        if not query.strip() or top_k <= 0:
            return []

        query_embedding = encode_query(query)

        """
            given 15  documents:
            (15x384).(384)=15
            eg:
            |a b c d|             |y|
            |s f g h|.|e r u t| = |j|
            |w r t u|             |l| 
        """
        scores = (
            self.document_embeddings @ query_embedding
        )

        top_indices = np.argsort(
            scores
        )[::-1][:top_k]

        result = []

        for index in top_indices:
            result.append({
                "document_id": int(index),
                "document": self.documents[index],
                "score":float(scores[index])
            })

        return result


if __name__ == "__main__":

    print("Loading semantic search engine...")

    engine = SemanticSearchEngine(DOCUMENTS)

    print("Search engine ready!")

    while True:

        query = input("\nSearch: ").strip()

        if query.lower() == "exit":
            break

        if not query:
            print("Please enter a query.")
            continue

        results = engine.search(query, top_k=3)

        for rank, result in enumerate(results, 1):

            print(
                f"\n{rank}. {result['document']}"
            )

            print(
                f"Similarity: {result['score']:.4f}"
            )





