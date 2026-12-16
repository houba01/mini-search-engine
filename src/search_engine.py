
import re

from src.file_reader import FileReader
from src.indexer import Indexer
from src.ranker import Ranker
from src.semantic_search import SemanticSearch
from src.hybrid_search import HybridSearch


class SearchEngine:

    def __init__(self):
        self.file_reader = FileReader()
        self.indexer = Indexer()
        self.ranker = Ranker()

        self.semantic = None
        self.hybrid = HybridSearch()

        self.documents = {}
        self.inverted_index = {}

    def load_documents(self):
        self.documents = self.file_reader.load_documents()
        self.inverted_index = self.indexer.build_index(self.documents)

        return len(self.documents)

    def keyword_search(self, query, top_k=5):
        if not query.strip():
            return []

        ranked_results = self.ranker.rank(
            query,
            self.documents,
            self.inverted_index
        )

        results = []

        for filename, score in ranked_results[:top_k]:
            results.append({
                "filename": filename,
                "content": self.documents[filename],
                "score": score
            })

        return results

    def phrase_search(self, query, top_k=5):
        """
        Search for an exact phrase inside documents.
        Search is case-insensitive.
        """

        phrase = query.strip()

        if not phrase:
            return []

        results = []

        for filename, content in self.documents.items():

            matches = list(
                re.finditer(
                    re.escape(phrase),
                    content,
                    re.IGNORECASE
                )
            )

            if matches:
                results.append({
                    "filename": filename,
                    "content": content,
                    "score": len(matches),
                    "match_count": len(matches)
                })

        results.sort(
            key=lambda result: result["score"],
            reverse=True
        )

        return results[:top_k]

    def semantic_search(self, query, top_k=5):
        if not query.strip():
            return []

        if self.semantic is None:
            self.semantic = SemanticSearch()
            self.semantic.index_documents(self.documents)

        return self.semantic.search(query, top_k)

    def hybrid_search(self, query, top_k=5):
        if not query.strip():
            return []

        keyword_results = self.keyword_search(
            query,
            top_k=len(self.documents)
        )

        semantic_results = self.semantic_search(
            query,
            top_k=len(self.documents)
        )

        return self.hybrid.combine(
            keyword_results,
            semantic_results,
            top_k
        )
