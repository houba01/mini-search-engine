
import re
from collections import Counter


class TextProcessor:

    STOP_WORDS = {
        "a", "an", "the", "and", "or", "but",
        "is", "are", "was", "were", "be", "been",
        "being", "am",
        "how", "what", "when", "where", "why",
        "which", "who",
        "can", "could", "should", "would",
        "do", "does", "did",
        "have", "has", "had",
        "to", "of", "in", "on", "at", "by",
        "for", "from", "with", "about", "into",
        "as", "this", "that", "these", "those",
        "it", "its", "we", "they", "them",
        "their", "our", "you", "your",
    }

    @staticmethod
    def tokenize(text):
        text = text.lower()

        words = re.findall(r"[a-z0-9]+", text)

        return [
            word for word in words
            if word not in TextProcessor.STOP_WORDS
        ]

    @staticmethod
    def word_frequencies(text):
        tokens = TextProcessor.tokenize(text)

        return Counter(tokens)
