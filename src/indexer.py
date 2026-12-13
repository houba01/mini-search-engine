
from collections import defaultdict
from src.text_processor import TextProcessor


class Indexer:

    def __init__(self):
        self.inverted_index = defaultdict(dict)

    def build_index(self, documents):
        self.inverted_index.clear()

        for document_name, content in documents.items():
            frequencies = TextProcessor.get_word_frequencies(content)

            for word, frequency in frequencies.items():
                self.inverted_index[word][document_name] = frequency

        return self.inverted_index

    def get_index(self):
        return dict(self.inverted_index)
