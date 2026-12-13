
from pathlib import Path

DOCUMENTS_FOLDER = Path("documents")


def search_files(query):
    results = []

    if not DOCUMENTS_FOLDER.exists():
        print("Documents folder not found!")
        return results

    for file_path in DOCUMENTS_FOLDER.glob("*.txt"):
        with open(file_path, "r", encoding="utf-8") as file:
            lines = file.readlines()

        count = 0
        matching_lines = []

        for line_number, line in enumerate(lines, start=1):
            occurrences = line.lower().count(query.lower())
            if occurrences > 0:
                count += occurrences
                matching_lines.append(line_number)

        if count > 0:
            results.append({
                "file": file_path.name,
                "count": count,
                "lines": matching_lines
            })

    return sorted(results, key=lambda x: x["count"], reverse=True)


def main():
    print("===== MINI SEARCH ENGINE =====")

    query = input("Enter your search query: ").strip()

    if not query:
        print("Please enter a search word.")
        return

    results = search_files(query)

    if not results:
        print("No results found.")
        return

    for result in results:
        print(f"\nFile: {result['file']}")
        print(f"Occurrences: {result['count']}")
        print(f"Lines: {result['lines']}")


if __name__ == "__main__":
    main()
