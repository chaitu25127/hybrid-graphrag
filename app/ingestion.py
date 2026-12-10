from pathlib import Path

from langchain_core.documents import Document

POLICY_DIR = Path(__file__).resolve().parents[1] / "data" / "policies"

def load_documents():

    documents = []

    if not POLICY_DIR.is_dir():
        print(f"Policy directory not found: {POLICY_DIR}")
        return documents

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
