
from src.search_engine import SearchEngine


# Evaluation dataset with manually selected relevant documents
EVALUATION_DATA = [
    {
        "query": "How can computers learn from data?",
        "relevant": {
            "machine_learning.txt",
            "artificial_intelligence.txt"
        }
    },
    {
        "query": "How can we keep information safe from hackers?",
        "relevant": {
            "computer_networks.txt",
            "databases.txt"
        }
    },
    {
        "query": "Which language is useful for programming?",
        "relevant": {
            "python.txt"
        }
    }
]


def precision_at_k(results, relevant, k=3):
    top_results = results[:k]

    if not top_results:
        return 0.0

    correct = sum(
        1 for result in top_results
        if result["filename"] in relevant
    )

    return correct / k


def recall_at_k(results, relevant, k=3):
    if not relevant:
        return 0.0

    top_results = results[:k]

    correct = sum(
        1 for result in top_results
        if result["filename"] in relevant
    )

    return correct / len(relevant)


def reciprocal_rank(results, relevant):
    for position, result in enumerate(results, start=1):
        if result["filename"] in relevant:
            return 1 / position

    return 0.0


def evaluate_method(engine, method):

    total_precision = 0
    total_recall = 0
    total_mrr = 0

    print(f"\n========== {method.upper()} SEARCH ==========")

    for item in EVALUATION_DATA:

        query = item["query"]
        relevant = item["relevant"]

        if method == "Keyword":
            results = engine.keyword_search(query, top_k=5)

        elif method == "Semantic":
            results = engine.semantic_search(query, top_k=5)

        else:
            results = engine.hybrid_search(query, top_k=5)

        precision = precision_at_k(results, relevant)
        recall = recall_at_k(results, relevant)
        mrr = reciprocal_rank(results, relevant)

        total_precision += precision
        total_recall += recall
        total_mrr += mrr

        print("\nQuery:", query)
        print("Relevant documents:", sorted(relevant))

        print("\nTop 3 Results:")

        for position, result in enumerate(results[:3], start=1):
            print(
                f"{position}. {result['filename']} "
                f"(Score: {result['score']:.4f})"
            )

        print("\nMetrics:")
        print(f"Precision@3: {precision:.4f}")
        print(f"Recall@3:    {recall:.4f}")
        print(f"MRR:         {mrr:.4f}")

    count = len(EVALUATION_DATA)

    return {
        "Precision@3": total_precision / count,
        "Recall@3": total_recall / count,
        "MRR": total_mrr / count
    }


def main():

    engine = SearchEngine()
    document_count = engine.load_documents()

    print("=" * 50)
    print("          SEARCH ENGINE EVALUATION")
    print("=" * 50)

    print(f"Indexed documents: {document_count}")
    print(f"Evaluation queries: {len(EVALUATION_DATA)}")

    methods = ["Keyword", "Semantic", "Hybrid"]
    all_results = {}

    for method in methods:
        all_results[method] = evaluate_method(engine, method)

    print("\n\n========== FINAL COMPARISON ==========")

    print(
        f"{'Method':<15}"
        f"{'Precision@3':<15}"
        f"{'Recall@3':<15}"
        f"{'MRR':<10}"
    )

    print("-" * 55)

    for method, metrics in all_results.items():

        print(
            f"{method:<15}"
            f"{metrics['Precision@3']:<15.4f}"
            f"{metrics['Recall@3']:<15.4f}"
            f"{metrics['MRR']:<10.4f}"
        )

    print("=" * 55)


if __name__ == "__main__":
    main()
