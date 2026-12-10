import sys
from pathlib import Path

# Allow both `python -m app.main` (from the repo root) and `python app/main.py`.
if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.ingestion import load_documents
from app.chunkings import split_document
from app.embeddings import create_vector_store
from app.graph_builder import build_graph
from app.qa_chain import ask_question

def main():

    documents=load_documents()

    chunks= split_document(documents)

    vectorstore = create_vector_store(chunks)

    build_graph(chunks)

    while(True):

        try:
            query = input("enter the question (type exit to quit): ")
        except (EOFError, KeyboardInterrupt):
            print("\nbreaking.......")
            break

        if query.lower().strip()=="exit":
            print("breaking.......")
            break

        if not query.strip():
            continue

        try:
            ans = ask_question(query, vectorstore)
        except Exception as exc:
            print(f"Failed to answer: {exc}")
            continue

        print(ans)

if __name__ == "__main__":
    main()
