import re
import numpy as np

from vector_math import cosine_similarity


documents = [
    "Python is used for artificial intelligence",
    "Machine learning models learn from data",
    "Football is a popular outdoor sport",
    "Doctors work in hospitals",
    "React is used for frontend development",
    "Artificial intelligence is used in healthcare",
    "Python is used for machine learning",
    "Hospitals use software to manage patients"
]

def tokenize(text: str) -> list[str]:
    return text.lower().split(" ")

def build_vocabulary(
        documents: list[str]
    ) -> list[str]:

    vocabulary = set()

    for document in documents:
        words = tokenize(document)
        vocabulary.update(words)

    return sorted(vocabulary)

vocabulary = build_vocabulary(documents)

"""
print(vocabulary)
print("Vocabulary size:", len(vocabulary))
"""

def vectorize(
        text: str,
        vocabulary: list[str]
    ) -> np.array:

    words = tokenize(text)

    vector = np.array([
        words.count(word)
        for word in vocabulary
    ])

    return vector

document_vectors = np.array([
    vectorize(document, vocabulary)
    for document in documents
])

"""
print(document_vectors)
print(document_vectors.shape)
"""

def search(query: str, top_k: int=3) -> list[dict]:

    query_vector = vectorize(query, vocabulary)

    if not np.any(query_vector):
        return []

    result = []

    for index, doc_vector in enumerate(
        document_vectors
    ):
        score = cosine_similarity(
            query_vector,
            doc_vector
        )

        if score > 0:
            result.append({
                "document": documents[index],
                "score": score
            })

    result.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return result[:top_k]

if __name__ == "__main__":

    while True:

        query = input("\nSearch: ").strip()

        if query.lower() == "exit":
            break

        if not query:
            print("Please enter a query.")
            continue

        results = search(query)

        if not results:
            print("No matching documents found.")
            continue

        for index, result in enumerate(results, 1):

            print(
                f"{index}. {result['document']}"
            )

            print(
                f"Similarity: {result['score']:.4f}"
            )
