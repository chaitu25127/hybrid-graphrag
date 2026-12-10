import re
import time

from langchain_experimental.graph_transformers import LLMGraphTransformer
from langchain_neo4j import Neo4jGraph

from app.config import (
    llm,
    NEO4J_URI,
    NEO4J_USERNAME,
    NEO4J_PASSWORD,
    NEO4J_DATABASE
)

# Connect to Neo4j
graph_db = Neo4jGraph(
    url=NEO4J_URI,
    username=NEO4J_USERNAME,
    password=NEO4J_PASSWORD,
    database=NEO4J_DATABASE
)

# Initialize transformer
transformer = LLMGraphTransformer(
    llm=llm
)

_RETRY_AFTER = re.compile(r"(?:try again|retry) in ([0-9.]+)\s*s", re.IGNORECASE)


def _retry_after(exc):
    """Seconds to wait when Groq reports a rate limit, otherwise None."""
    match = _RETRY_AFTER.search(str(exc))
    if not match:
        return None
    return min(float(match.group(1)) + 0.5, 30.0)

def build_graph(chunks):

    # Extract graph information
    graph_documents = []

    for chunk in chunks:

        for attempt in range(3):
            try:
                graph_documents.extend(
                    transformer.convert_to_graph_documents([chunk])
                )
                break
            except Exception as exc:
                wait = _retry_after(exc)
                if wait is not None and attempt < 2:
                    print(f"Rate limited, retrying in {wait:.1f}s...")
                    time.sleep(wait)
                    continue

                print(
                    f"Skipping chunk {chunk.metadata.get('chunk_id', '?')}: {exc}"
                )
                break

    if not graph_documents:
        print("\nNo graph documents extracted; skipping Neo4j write.")
        return

    # Store graph in Neo4j
    graph_db.add_graph_documents(
        graph_documents,
        baseEntityLabel=True,
        include_source=True
    )

    print("\nKnowledge graph successfully created!")


GRAPH_SEARCH_CYPHER = """
MATCH (source)-[relationship]->(target)
WHERE any(word IN $words WHERE toLower(source.id) CONTAINS toLower(word)
                             OR toLower(target.id) CONTAINS toLower(word))
RETURN source.id AS source, type(relationship) AS relationship, target.id AS target
LIMIT $k
"""


def graph_search(query, k=10):
    """Return entity/relationship facts from Neo4j matching the query terms."""

    words = [
        word
        for word in re.findall(r"[A-Za-z0-9_-]+", query)
        if len(word) > 2
    ]

    if not words:
        return []

    try:
        return graph_db.query(
            GRAPH_SEARCH_CYPHER,
            params={"words": words, "k": k}
        )
    except Exception as exc:
        print(f"Graph retrieval skipped: {exc}")
        return []
