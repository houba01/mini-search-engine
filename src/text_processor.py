
import re
from collections import Counter


class TextProcessor:

    @staticmethod
    def normalize(text: str) -> str:
        """Convert text to lowercase and remove unnecessary symbols."""
        text = text.lower()
        text = re.sub(r"[^a-z0-9\s]", " ", text)
        text = re.sub(r"\s+", " ", text)
        return text.strip()

    @staticmethod
    def tokenize(text: str) -> list[str]:
        """Split normalized text into individual words."""
        return TextProcessor.normalize(text).split()

    @staticmethod
    def get_word_frequencies(text: str) -> Counter:
        """Count how many times each word appears."""
        return Counter(TextProcessor.tokenize(text))
