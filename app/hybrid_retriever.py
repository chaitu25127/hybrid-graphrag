from app.vector_retriever import vector_search
from app.graph_builder import graph_search

def hybrid_search(query,vectorstore):

    #vector retrieval
    vector_results = vector_search(
        vectorstore,
        query
    )

    #graph retrieval
    graph_results = graph_search(query)

    #format vector context
    vector_context = "\n".join(
        [
            doc.page_content
            for doc in vector_results
        ]
    )

    #graph
    graph_context = "\n".join(
        [
            str(result)
            for result in graph_results
        ]
    )

    combined_context=f"""
    VECTOR RETRIEVAL RESULTS:
    {vector_context}
    GRAPH RETRIEVAL RESULTS:
    {graph_context}
    """

    return combined_context
