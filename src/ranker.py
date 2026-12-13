
import math


class Ranker:

    def calculate_idf(self, total_documents, document_frequency):
        return math.log(
            (total_documents + 1) / (document_frequency + 1)
        ) + 1

    def calculate_scores(self, query_words, index, total_documents):
        scores = {}

        for word in query_words:
            if word not in index:
                continue

            documents = index[word]
            idf = self.calculate_idf(
                total_documents,
                len(documents)
            )

            for document_name, frequency in documents.items():
                tf = 1 + math.log(frequency)
                score = tf * idf

                scores[document_name] = (
                    scores.get(document_name, 0) + score
                )

        return dict(
            sorted(scores.items(), key=lambda item: item[1], reverse=True)
        )
