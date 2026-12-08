from sentence_transformers import SentenceTransformer

import numpy as np

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2",
    device="cpu"
)

print("Model loaded successfully")

#Generate embedding
sentence = "Doctors work in hospitals"
embedding = model.encode(sentence)

print(embedding)
print("Type:", type(embedding))
print("Shape:", embedding.shape)            #(384,)
print("Dimensions:", len(embedding))

# Generating multiple embeddings
sentences = [
    "I love playing football",
    "I enjoy playing soccer",
    "Doctors work in hospitals",
    "Python is a programming language"
]

embeddings = model.encode(sentences)

print(embeddings.shape)                     #(4,384) as we generated embeddings for 4 sentences


def cosine_similarity(
        a: np.array,
        b: np.array
    ) -> float:

    nume = np.dot(a, b)
    deno = (np.linalg.norm(a)*np.linalg.norm(b))

    if deno == 0:
        return 0.0

    return float(nume/deno)

football = embeddings[0]
soccer = embeddings[1]
doctor = embeddings[2]
python = embeddings[3]

print(
    "Football vs Soccer:", cosine_similarity(football, soccer)
)

print(
    "Football vs Doctor:", cosine_similarity(football, doctor)
)

# Embedding normalization
embeddings = model.encode(
    sentences,
    normalize_embeddings=True
)

print(
    np.linalg.norm(
        embeddings,
        axis=1
    )
)

"""
    similarity matrix
      a b c d
    a 1 * * *
    b * 1 * *
    c * * 1 *
    d * * * 1

"""

similarity_matrix = (
    embeddings @ embeddings.T
)

print(similarity_matrix.shape)
print(
    np.round(similarity_matrix, 3)          # rounding up to 3 decimal places
)

