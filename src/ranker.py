
import math
import re


class Ranker:

    def __init__(self, b=0.75):
        self.b = b

    def calculate_idf(self, total_documents, document_frequency):
        if total_documents <= 0 or document_frequency <= 0:
            return 0

        return math.log(
            1 + (
                total_documents - document_frequency + 0.5
            ) / (document_frequency + 0.5)
        )

    def rank(self, query, documents, inverted_index):

        if not query or not documents or not inverted_index:
            return []

        # Tokenize the query
        query_words = re.findall(r"[a-z0-9]+", query.lower())

        # Keep only words available in the index
        query_words = [
            word for word in query_words
            if word in inverted_index
        ]

        if not query_words:
            return []

        total_documents = len(documents)

        # Calculate document lengths
        document_lengths = {}

        for filename, content in documents.items():
            words = re.findall(r"[a-z0-9]+", content.lower())
            document_lengths[filename] = len(words)

        average_length = (
            sum(document_lengths.values()) / total_documents
        )

        if average_length <= 0:
            return []

        scores = {}

        for word in query_words:

            postings = inverted_index[word]
            document_frequency = len(postings)

            idf = self.calculate_idf(
                total_documents,
                document_frequency
            )

            for filename, frequency in postings.items():

                document_length = document_lengths.get(filename, 0)

                if frequency <= 0 or document_length <= 0:
                    continue

                tf = 1 + math.log(frequency)

                normalization = (
                    1 - self.b
                    + self.b * (document_length / average_length)
                )

                score = (tf * idf) / normalization

                scores[filename] = (
                    scores.get(filename, 0) + score
                )

        # Return results in descending order
        return sorted(
            scores.items(),
            key=lambda item: item[1],
            reverse=True
        )
