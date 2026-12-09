# Hybrid GraphRAG

A Jupyter notebook that builds a hybrid retrieval system over Neo4j: graph-based entity/relationship
extraction combined with vector and full-text search. Chat runs on the Groq free tier and embeddings
run locally, so no paid API is required.

## What is in the notebook

`Hybrid-GraphRag.ipynb` is organised in sections:

1. **Config** — loads credentials from `.env` and validates that nothing is missing.
2. **Imports** — LangChain, LangChain-Neo4j and Pydantic imports.
3. **Database check** — creates the Neo4j database if it does not exist yet.
4. **Models and graph connection** — Groq chat model, local FastEmbed embeddings, and a `Neo4jGraph`
   connection with schema refresh.
5. **Corpus** — three ~600-word business-policy documents as LangChain `Document` objects, each with
   `title`, `source` and `domain` metadata:
   - MedFridge ↔ NordicCare — pharma cold-chain distribution (`pharma`)
   - HelioStack ↔ Acme — enterprise SaaS service levels (`saas`)
   - Fobco ↔ RhineChem — trade finance letter of credit (`trade-finance`)

## Prerequisites

- Python 3.12 with the packages in `requirements.txt`
- Neo4j 2026.x (or 5.x) running locally, with the **APOC** plugin installed and enabled
- A free Groq API key — https://console.groq.com/keys

## Setup

```bash
git clone https://github.com/chaitu25127/hybrid-graphrag.git
cd hybrid-graphrag
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
```

Create a `.env` file from the template and fill it in:

```bash
copy .env.example .env          # Windows
```

```ini
GROQ_API_KEY=gsk_...
NEO4J_URI=neo4j://127.0.0.1:7687
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=your-password
NEO4J_DATABASE=hybrid-graphrag-demo
```

## Running

Open `Hybrid-GraphRag.ipynb` and run the cells from top to bottom.

- Chat model: `openai/gpt-oss-120b` on Groq. Other models available on Groq can be used by changing
  the `model` argument in the models cell.
- Embeddings: `BAAI/bge-small-en-v1.5` via FastEmbed (384 dimensions, downloaded once and cached
  locally). No OpenAI key is required.

## Security notes

- `.env` is git-ignored. Never commit real API keys.
- If a key is ever exposed, rotate it in the provider console and update `.env`.

## Troubleshooting

- `Missing required environment variables` — `.env` is missing or a value is empty.
- `Could not use APOC procedures` — install the APOC plugin for your Neo4j DBMS and restart it.
- `ServiceUnavailable: Unable to retrieve routing information` — Neo4j is not running on the
  configured URI.
