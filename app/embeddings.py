from pathlib import Path

from langchain_chroma import Chroma
from app.config import embeddings

vector_path = Path(__file__).resolve().parents[1] / "chroma_db"
collection_name = "business_policies"

def create_vector_store(chunks):

    if not chunks:
        print("No chunks to index - skipping vector store creation.")
        return None

    # Rebuild the collection on every run so re-indexing does not duplicate chunks.
    try:
        existing = Chroma(
            collection_name=collection_name,
            embedding_function=embeddings,
            persist_directory=str(vector_path)
        )
        existing.delete_collection()
        print("Cleared existing vector collection")
    except Exception:
        pass

    ids = [
        chunk.metadata.get("chunk_id", f"chunk_{i}")
        for i, chunk in enumerate(chunks)
    ]

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        ids=ids,
        collection_name=collection_name,
        persist_directory=str(vector_path)
    )
    print("documents stored in vector store")

    return vectorstore
