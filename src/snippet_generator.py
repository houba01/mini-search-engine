
import re


class SnippetGenerator:

    @staticmethod
    def generate_snippets(content, query, max_snippets=3):
        if not content or not query.strip():
            return []

        query_words = re.findall(r"[a-zA-Z0-9]+", query.lower())

        lines = content.splitlines()
        results = []

        for line_number, line in enumerate(lines, start=1):
            line_words = re.findall(r"[a-zA-Z0-9]+", line.lower())

            if not line.strip():
                continue

            # Exact phrase match
            exact_match = query.lower() in line.lower()

            # Match individual query words
            word_match = any(
                word in line_words for word in query_words
            )

            if exact_match or word_match:
                results.append({
                    "line_number": line_number,
                    "text": line.strip()
                })

            if len(results) >= max_snippets:
                break

        # If no matching line is found, show a short preview
        if not results and lines:
            for line_number, line in enumerate(lines, start=1):
                if line.strip():
                    results.append({
                        "line_number": line_number,
                        "text": line.strip()
                    })
                    break

        return results
