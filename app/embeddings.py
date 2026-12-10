from langchain_chroma import Chroma
from app.config import embeddings

vector_path = "./chroma_db"

def create_vector_store(chunks):
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name="business_policies",
        persist_directory=vector_path
    )
    print("documents stored in vector store")

    return vectorstore