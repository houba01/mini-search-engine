
from pathlib import Path


class FileReader:

    def __init__(self, directory="documents"):
        self.directory = Path(directory)

    def load_documents(self):
        documents = {}

        # Check whether the documents folder exists
        if not self.directory.exists():
            print(f"Error: Folder '{self.directory}' does not exist.")
            return documents

        if not self.directory.is_dir():
            print(f"Error: '{self.directory}' is not a directory.")
            return documents

        files = list(self.directory.glob("*.txt"))

        if not files:
            print("Warning: No TXT documents found.")
            return documents

        for file_path in files:
            try:
                content = file_path.read_text(encoding="utf-8")

                if not content.strip():
                    print(f"Warning: {file_path.name} is empty. Skipped.")
                    continue

                documents[file_path.name] = content

            except PermissionError:
                print(f"Error: Permission denied: {file_path.name}")

            except UnicodeDecodeError:
                print(f"Error: Cannot decode file: {file_path.name}")

            except OSError as error:
                print(f"Error reading {file_path.name}: {error}")

        return documents
