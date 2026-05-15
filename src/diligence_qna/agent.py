"""LLM-authored answer with strict citation discipline."""

from __future__ import annotations

import os

from .core import Index, assemble_snippets
from .schema import Answer, Citation

try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass

REDACT_KEYWORDS = {"ssn", "social security", "salary", "personal", "passport", "ein:"}


def _redact_check(snippets: list[str]) -> bool:
    blob = " ".join(snippets).lower()
    return any(k in blob for k in REDACT_KEYWORDS)


def offline_answer(idx: Index, qid: str, question: str) -> Answer:
    hits = assemble_snippets(idx, question, k=3)
    citations = [Citation(doc_id=d.doc_id, title=d.title, snippet=snip) for d, snip, _ in hits]
    if not citations:
        return Answer(qid=qid, question=question,
                      answer_text="No VDR document indexed against this question.",
                      citations=[], confidence=0.0, redact_flag=False)
    top_snip = citations[0].snippet
    return Answer(
        qid=qid, question=question,
        answer_text=f"Based on the VDR: {top_snip}",
        citations=citations,
        confidence=min(1.0, hits[0][2] / 10.0),
        redact_flag=_redact_check([c.snippet for c in citations]),
    )


def answer_question(idx: Index, qid: str, question: str) -> Answer:
    if not os.getenv("OPENAI_API_KEY") and not os.getenv("ANTHROPIC_API_KEY"):
        return offline_answer(idx, qid, question)
    base = offline_answer(idx, qid, question)
    if not base.citations:
        return base
    from openai import OpenAI
    client = OpenAI()
    refs = "\n\n".join(f"[{c.doc_id}] {c.title}: {c.snippet}" for c in base.citations)
    r = client.chat.completions.create(
        model=os.getenv("LLM_MODEL", "gpt-4o-mini"),
        messages=[
            {"role": "system", "content": "You are sell-side counsel. Answer ONLY from cited VDR. If the cited material is insufficient, say so."},
            {"role": "user", "content": f"Question: {question}\n\nCited VDR material:\n{refs}\n\n"
                                        f"Write a direct, sourced answer. Cite by [doc_id]."},
        ],
    )
    base.answer_text = r.choices[0].message.content or base.answer_text
    return base
