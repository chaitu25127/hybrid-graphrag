
def vector_search(vectorstore, query):

    results = vectorstore.similarity_search(
        query,
        k=5
    )

    return results