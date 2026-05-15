"""Diligence Q&A — VDR docs → buyer Q&A agent with source citations."""

from .agent import answer_question, offline_answer
from .core import build_index, retrieve
from .schema import Answer, Citation, Document, QALog, Question

__version__ = "0.1.0"

__all__ = [
    "Document", "Question", "Citation", "Answer", "QALog",
    "build_index", "retrieve",
    "answer_question", "offline_answer",
]
