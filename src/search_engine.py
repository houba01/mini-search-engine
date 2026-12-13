
from src.text_processor import TextProcessor
from src.file_reader import FileReader
from src.indexer import Indexer
from src.ranker import Ranker


class SearchEngine:

    def __init__(self, documents_path="documents"):
        self.reader = FileReader(documents_path)
        self.indexer = Indexer()
        self.ranker = Ranker()
        self.documents = {}
        self.index = {}

    def build(self):
        self.documents = self.reader.load_documents()
        self.index = self.indexer.build_index(self.documents)

        return len(self.documents)

    def search(self, query):
        query_words = TextProcessor.tokenize(query)

        if not query_words:
            return {}

        return self.ranker.calculate_scores(
            query_words,
            self.index,
            len(self.documents)
        )
