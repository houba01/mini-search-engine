
from pathlib import Path


class FileReader:

    def __init__(self, documents_path="documents"):
        self.documents_path = Path(documents_path)

    def load_documents(self):
        documents = {}

        if not self.documents_path.exists():
            raise FileNotFoundError(
                f"Directory not found: {self.documents_path}"
            )

        for file_path in self.documents_path.glob("*.txt"):
            try:
                content = file_path.read_text(encoding="utf-8")
                documents[file_path.name] = content

            except (OSError, UnicodeDecodeError) as error:
                print(f"Cannot read {file_path.name}: {error}")

        return documents
