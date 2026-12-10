from pathlib import Path
from langchain_core.documents import Document

POLICY_DIR = Path("data/policies")

def load_documents():

    documents = []

    for file_path in POLICY_DIR.glob("*.txt"):

        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()

        doc = Document(
            page_content=text,
            metadata={
                "policy_id": file_path.stem,
                "source": file_path.name
            }
        )

        documents.append(doc)

    print(f"Loaded {len(documents)} policy documents")

    return documents