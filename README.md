# Hybrid GraphRAG

A hybrid retrieval system over Neo4j: graph-based entity/relationship extraction combined with vector
search. Chat runs on the Google Gemini free tier and embeddings run locally, so no paid API is
required.

## What is in the project

`app/` is organised in modules:

1. **`config.py`** — loads credentials from `.env`, validates that nothing is missing, and builds the
   Gemini chat model plus local embeddings.
2. **`ingestion.py` / `chunkings.py`** — loads the policy corpus and splits it into chunks.
3. **`embeddings.py`** — stores chunks in the local Chroma vector store.
4. **`graph_builder.py`** — extracts entities/relationships into Neo4j and serves `graph_search`.
5. **`hybrid_retriever.py` / `qa_chain.py`** — combines vector + graph context and answers questions.
6. **Corpus** — business-policy documents in `data/policies`:
   - HR-001 — employment, probation and notice periods (`HR-001`)
   - IT-003 — remote work and information security (`IT-003`)
   - LV-002 — leave and attendance (`LV-002`)

## Prerequisites

- Python 3.12 with the packages in `requirements.txt`
- Neo4j 2026.x (or 5.x) running locally, with the **APOC** plugin installed and enabled
- A free Google Gemini API key — https://aistudio.google.com/api-keys

## Setup

```bash
git clone https://github.com/chaitu25127/hybrid-graphrag.git
cd hybrid-graphrag
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
```

Create a `.env` file in the repo root and fill it in:

```ini
GOOGLE_API_KEY=...
NEO4J_URI=neo4j://127.0.0.1:7687
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=your-password
NEO4J_DATABASE=hybrid-graphrag-demo
```

## Running

From the repo root:

```bash
python -m app.main
```

`python app/main.py` also works. The script indexes `data/policies`, builds the Neo4j knowledge
graph, then answers questions from the terminal (type `exit` to quit).

- Chat model: `gemini-3.5-flash-lite` (Gemini free tier). `gemini-2.5-flash` is retired for new API
  keys, so use a current model when changing the `model` argument in `app/config.py`.
- Embeddings: `sentence-transformers/all-MiniLM-L6-v2` (384 dimensions, downloaded once and cached
  locally). No OpenAI key is required.

## Security notes

- `.env` is git-ignored. Never commit real API keys.
- If a key is ever exposed, rotate it in the provider console and update `.env`.

## Troubleshooting

- `Missing required environment variables` — `.env` is missing or a value is empty.
- `Could not use APOC procedures` — install the APOC plugin for your Neo4j DBMS and restart it.
- `ServiceUnavailable: Unable to retrieve routing information` — Neo4j is not running on the
  configured URI.
