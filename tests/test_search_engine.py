
import unittest
from src.search_engine import SearchEngine


class TestSearchEngine(unittest.TestCase):

    def setUp(self):
        self.engine = SearchEngine()
        self.engine.load_documents()

    def test_documents_are_loaded(self):
        self.assertGreater(len(self.engine.documents), 0)

    def test_inverted_index_is_created(self):
        self.assertGreater(len(self.engine.inverted_index), 0)

    def test_keyword_search_returns_results(self):
        results = self.engine.keyword_search("python")
        self.assertGreater(len(results), 0)

    def test_keyword_search_result_has_filename(self):
        results = self.engine.keyword_search("database")

        if results:
            self.assertIn("filename", results[0])

    def test_empty_query_returns_no_results(self):
        results = self.engine.keyword_search("")
        self.assertEqual(results, [])


if __name__ == "__main__":
    unittest.main()
