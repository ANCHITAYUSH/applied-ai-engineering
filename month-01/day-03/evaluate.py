from documents import DOCUMENTS
from lexical_search import LexicalSearchEngine
from semantic_search import SemanticSearchEngine


TEST_CASES = [
    ("soccer", 2),
    ("physician", 3),
    ("relational database", 8),
    ("frontend user interfaces", 4),
    ("version control", 14),
    ("software containers", 10),
    ("jogging and heart health", 11),
    ("Python web framework", 9),
    ("models learning from data", 1),
    ("medical treatment for patients", 13)
]

def evaluate(engine, test_cases):

    top_1_correct = 0
    top_3_correct = 0

    for query, expected_id in test_cases:

        results = engine.search(query, top_k=3)

        retrieved_ids = [
            result["document_id"]
            for result in results
        ]

        if retrieved_ids:

            if retrieved_ids[0] == expected_id:
                top_1_correct += 1

        if expected_id in retrieved_ids:
            top_3_correct += 1

        print(
            f"Query: {query} | "
            f"Expected: {expected_id} | "
            f"Retrieved: {retrieved_ids}"
        )

    total = len(test_cases)

    return {
        "top_1_accuracy": top_1_correct / total,
        "top_3_accuracy": top_3_correct / total
    }

if __name__ == "__main__":

    """
    Semantic search is not always better than keyword search. Keyword search can be particularly effective for exact identifiers, product codes, names and technical terminology.
    """
    lexical = LexicalSearchEngine(DOCUMENTS)

    semantic = SemanticSearchEngine(DOCUMENTS)

    print("\nLEXICAL SEARCH")

    lexical_metrics = evaluate(
        lexical,
        TEST_CASES
    )

    print("\nSEMANTIC SEARCH")

    semantic_metrics = evaluate(
        semantic,
        TEST_CASES
    )

    print("\nFINAL RESULTS")

    print("Lexical:", lexical_metrics)
    print("Semantic:", semantic_metrics)