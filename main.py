
from src.search_engine import SearchEngine
from src.snippet_generator import SnippetGenerator


def display_results(results, query, documents):
    if not results:
        print("\nNo results found.")
        return

    print("\n========== SEARCH RESULTS ==========")

    for index, result in enumerate(results, start=1):

        if isinstance(result, dict):
            filename = result.get("filename", "Unknown")
            score = result.get("score", 0)
            content = result.get(
                "content",
                documents.get(filename, "")
            )
            match_count = result.get("match_count")

        else:
            filename = result[0]
            score = result[1]
            content = documents.get(filename, "")
            match_count = None

        print(f"\n{index}. {filename}")
        print(f"Score: {score:.4f}")

        if match_count is not None:
            print(f"Exact phrase occurrences: {match_count}")

        snippets = SnippetGenerator.generate_snippets(
            content, query
        )

        print("\nRelevant snippets:")

        if snippets:
            for snippet in snippets:
                print(
                    f"[Line {snippet['line_number']}] "
                    f"{snippet['text']}"
                )
        else:
            print("No preview available.")

    print("\n====================================")


def main():

    try:
        engine = SearchEngine()
        engine.load_documents()

    except (OSError, ValueError) as error:
        print(f"\nUnable to initialize the search engine: {error}")
        return

    except Exception as error:
        print(f"\nUnexpected initialization error: {error}")
        return

    if not engine.documents:
        print("\nNo documents available. Please check the documents folder.")
        return

    print(f"\n{len(engine.documents)} documents loaded successfully!")

    while True:

        print("\n========== MINI SEARCH ENGINE ==========")
        print("1. Keyword Search")
        print("2. Semantic Search")
        print("3. Hybrid Search")
        print("4. Phrase Search")
        print("5. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "5":
            print("\nThank you for using Mini Search Engine!")
            break

        if choice not in ["1", "2", "3", "4"]:
            print("\nInvalid option. Please choose between 1 and 5.")
            continue

        query = input("\nEnter your search query: ").strip()

        if not query:
            print("\nError: Search query cannot be empty.")
            continue

        try:
            if choice == "1":
                results = engine.keyword_search(query)

            elif choice == "2":
                results = engine.semantic_search(query)

            elif choice == "3":
                results = engine.hybrid_search(query)

            else:
                results = engine.phrase_search(query)

            display_results(results, query, engine.documents)

        except Exception as error:
            print(f"\nSearch error: {error}")
            print("Please try again with another query.")


if __name__ == "__main__":
    main()
