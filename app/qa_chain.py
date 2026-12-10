import re
import time

from app.config import llm
from app.hybrid_retriever import hybrid_search

_RETRY_AFTER = re.compile(r"(?:try again|retry) in ([0-9.]+)\s*s", re.IGNORECASE)


def _response_text(response):
    """Normalize message content to plain text (Gemini returns content blocks)."""

    text = getattr(response, "text", None)
    if isinstance(text, str) and text.strip():
        return text.strip()

    content = response.content

    if isinstance(content, str):
        return content

    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, dict):
                parts.append(block.get("text", ""))
            elif isinstance(block, str):
                parts.append(block)
        return "".join(parts).strip()

    return str(content)


def _invoke_with_retry(prompt, attempts=3):
    for attempt in range(attempts):
        try:
            return llm.invoke(prompt)
        except Exception as exc:
            wait = _RETRY_AFTER.search(str(exc))
            if wait is not None and attempt < attempts - 1:
                delay = min(float(wait.group(1)) + 0.5, 30.0)
                print(f"Rate limited, retrying in {delay:.1f}s...")
                time.sleep(delay)
                continue
            raise


def ask_question(query, vectorstore):

    context = hybrid_search(
        query,
        vectorstore
    )

    prompt = f"""
    You are a Business Policy Analyst.

    Answer the question using the retrieved context.

    If information is insufficient, say so.
    Do not invent policies.

    CONTEXT:
    {context}

    QUESTION:
    {query}

    Provide a clear answer with policy references.
    """

    response = _invoke_with_retry(prompt)

    return _response_text(response)
