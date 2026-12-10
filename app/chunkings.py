from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_document(docs):
    text_splitter= RecursiveCharacterTextSplitter(
        chunk_size=512,
        chunk_overlap=80,
        separators=["\n## ", "\n### ", "\n\n", "\n", " "]
    )

    chunks = text_splitter.split_documents(docs)

    for i, chunk in enumerate(chunks):
        chunk.metadata["chunk_id"] = f"chunk_{i}"

    print(f"Created {len(chunks)} chunks")

    return chunks

