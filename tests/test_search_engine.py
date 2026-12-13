
import unittest
import tempfile
from pathlib import Path

from src.search_engine import SearchEngine


class TestSearchEngine(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        folder = Path(self.temp_dir.name)

        (folder / "python.txt").write_text(
            "Python programming language Python",
            encoding="utf-8"
        )

        (folder / "database.txt").write_text(
            "Database management system SQL",
            encoding="utf-8"
        )

        self.engine = SearchEngine(folder)
        self.engine.build()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_documents_loaded(self):
        self.assertEqual(len(self.engine.documents), 2)

    def test_python_search(self):
        results = self.engine.search("python")
        self.assertIn("python.txt", results)

    def test_unknown_word(self):
        results = self.engine.search("blockchain")
        self.assertEqual(results, {})

    def test_empty_query(self):
        results = self.engine.search("")
        self.assertEqual(results, {})


if __name__ == "__main__":
    unittest.main()
