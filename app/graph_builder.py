from langchain_experimental.graph_transformers import LLMGraphTransformer
from langchain_neo4j import Neo4jGraph
from app.chunkings import split_document
from app.ingestion import load_documents


from app.config import llm
import os

from dotenv import load_dotenv

load_dotenv()
NEO4J_URI = os.getenv("NEO4J_URI")
NEO4J_USERNAME = os.getenv("NEO4J_USERNAME")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")
NEO4J_DATABASE = os.getenv("NEO4J_DATABASE")
 
# Connect to Neo4j
graph = Neo4jGraph(
    url=NEO4J_URI,
    username=NEO4J_USERNAME,
    password=NEO4J_PASSWORD,
    database=NEO4J_DATABASE
)

# Initialize transformer
transformer = LLMGraphTransformer(
    llm=llm,
    allowed_nodes=[
        "Employee",
        "Policy",
        "Benefit",
        "Department",
        "Approval",
        "Requirement"
    ],
    allowed_relationships=[
        "ELIGIBLE_FOR",
        "REQUIRES",
        "APPROVES",
        "GOVERNS",
        "APPLIES_TO"
    ]
)
docs=load_documents()
chunks = split_document(docs)
graph_documents = transformer.convert_to_graph_documents(chunks)

for doc in graph_documents:
    print("\nNODES:")
    for node in doc.nodes:
        print(node.id, node.type)

    print("\nRELATIONSHIPS:")
    for rel in doc.relationships:
        print(rel.source.id, "->", rel.type, "->", rel.target.id)

graph.add_graph_documents(
    graph_documents,
    baseEntityLabel=True,
    include_source=True
)
