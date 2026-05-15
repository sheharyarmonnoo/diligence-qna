"""Schemas for VDR docs, questions, citations, and Q&A log."""

from __future__ import annotations

from pydantic import BaseModel, Field


class Document(BaseModel):
    doc_id: str
    title: str
    text: str
    section: str | None = None


class Question(BaseModel):
    qid: str
    text: str
    category: str = "general"


class Citation(BaseModel):
    doc_id: str
    title: str
    snippet: str


class Answer(BaseModel):
    qid: str
    question: str
    answer_text: str
    citations: list[Citation] = Field(default_factory=list)
    confidence: float = Field(ge=0.0, le=1.0)
    redact_flag: bool = False


class QALog(BaseModel):
    answers: list[Answer]
    coverage_pct: float
