
from src.search_engine import SearchEngine


def main():
    engine = SearchEngine("documents")

    try:
        count = engine.build()
    except FileNotFoundError as error:
        print(error)
        return

    print("=" * 45)
    print("       MINI SEARCH ENGINE")
    print("=" * 45)
    print(f"Indexed documents: {count}")

    while True:
        query = input("\nEnter search query (or 'exit'): ").strip()

        if query.lower() == "exit":
            print("Goodbye!")
            break

        results = engine.search(query)

        if not results:
            print("No matching documents found.")
            continue

        print("\nSearch Results:")

        for rank, (filename, score) in enumerate(results.items(), 1):
            print(f"{rank}. {filename} | Score: {score:.4f}")


if __name__ == "__main__":
    main()
