
class HybridSearch:
    def __init__(self, keyword_weight=0.4, semantic_weight=0.6):
        self.keyword_weight = keyword_weight
        self.semantic_weight = semantic_weight

    def _extract_results(self, results):
        extracted = {}

        for result in results:
            if isinstance(result, dict):
                filename = result.get("filename")
                score = result.get("score", 0)
                content = result.get("content", "")
            else:
                filename, score = result[0], result[1]
                content = ""

            if filename:
                extracted[filename] = {
                    "score": float(score),
                    "content": content
                }

        return extracted

    def _normalize_scores(self, results):
        if not results:
            return {}

        max_score = max(
            item["score"] for item in results.values()
        )

        if max_score <= 0:
            return {
                filename: 0.0
                for filename in results
            }

        return {
            filename: item["score"] / max_score
            for filename, item in results.items()
        }

    def combine(self, keyword_results, semantic_results, top_k=5):
        keyword_data = self._extract_results(keyword_results)
        semantic_data = self._extract_results(semantic_results)

        keyword_scores = self._normalize_scores(keyword_data)
        semantic_scores = self._normalize_scores(semantic_data)

        all_filenames = set(keyword_data) | set(semantic_data)

        combined_results = []

        for filename in all_filenames:
            keyword_score = keyword_scores.get(filename, 0.0)
            semantic_score = semantic_scores.get(filename, 0.0)

            final_score = (
                self.keyword_weight * keyword_score
                + self.semantic_weight * semantic_score
            )

            content = (
                semantic_data.get(filename, {}).get("content")
                or keyword_data.get(filename, {}).get("content", "")
            )

            combined_results.append({
                "filename": filename,
                "content": content,
                "score": final_score,
                "keyword_score": keyword_score,
                "semantic_score": semantic_score
            })

        combined_results.sort(
            key=lambda item: item["score"],
            reverse=True
        )

        return combined_results[:top_k]
