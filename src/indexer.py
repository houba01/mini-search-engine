
from collections import defaultdict
from src.text_processor import TextProcessor


class Indexer:

    def __init__(self):
        self.inverted_index = defaultdict(dict)

    def build_index(self, documents):
        self.inverted_index.clear()

        for filename, content in documents.items():
            frequencies = TextProcessor.word_frequencies(content)

            for word, frequency in frequencies.items():
                self.inverted_index[word][filename] = frequency

        return self.inverted_index

    def get_postings(self, word):
        return self.inverted_index.get(word, {})
