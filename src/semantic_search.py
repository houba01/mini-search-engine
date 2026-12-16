
import numpy as np
from sentence_transformers import SentenceTransformer


class SemanticSearch:

    def __init__(
        self,
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    ):
        self.model_name = model_name
        self.model = None
        self.document_embeddings = None
        self.document_names = []
        self.document_contents = {}

    def load_model(self):
        if self.model is None:
            self.model = SentenceTransformer(
                self.model_name,
                device="cpu"
            )
        return self.model

    def build_index(self, documents):

        self.document_names = []
        self.document_contents = {}
        self.document_embeddings = None

        if not documents:
            return

        self.load_model()

        self.document_names = list(documents.keys())
        self.document_contents = documents.copy()

        texts = [
            documents[name]
            for name in self.document_names
        ]

        self.document_embeddings = self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True,
            show_progress_bar=False
        )

    # Compatibility with SearchEngine
    def index_documents(self, documents):
        return self.build_index(documents)

    def search(self, query, top_k=5):

        if not query or not query.strip():
            return []

        if self.document_embeddings is None:
            return []

        try:
            self.load_model()

            query_embedding = self.model.encode(
                [query],
                convert_to_numpy=True,
                normalize_embeddings=True,
                show_progress_bar=False
            )

            scores = np.dot(
                self.document_embeddings,
                query_embedding[0]
            )

            results = []

            for i, score in enumerate(scores):

                filename = self.document_names[i]

                results.append({
                    "filename": filename,
                    "content": self.document_contents[filename],
                    "score": float(score)
                })

            results.sort(
                key=lambda item: item["score"],
                reverse=True
            )

            return results[:top_k]

        except Exception as error:
            raise RuntimeError(
                f"Semantic search failed: {error}"
            ) from error
