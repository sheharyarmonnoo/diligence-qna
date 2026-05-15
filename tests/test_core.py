"""Deterministic tests for the diligence Q&A retriever."""

import json
from pathlib import Path

import pytest

from diligence_qna import Document, build_index, offline_answer, retrieve

SAMPLE = Path(__file__).resolve().parents[1] / "examples" / "vdr.json"


@pytest.fixture()
def idx():
    raw = json.loads(SAMPLE.read_text(encoding="utf-8"))
    docs = [Document.model_validate(d) for d in raw["documents"]]
    return build_index(docs)


def test_index_contains_all_docs(idx):
    assert len(idx.docs) == 5
    assert idx.vocab_size > 50


def test_retrieve_finds_concentration_doc(idx):
    hits = retrieve(idx, "customer concentration", k=1)
    assert hits
    assert hits[0][0].doc_id == "D1"


def test_retrieve_finds_covenants_doc(idx):
    hits = retrieve(idx, "credit facility covenants leverage DSCR", k=1)
    assert hits[0][0].doc_id == "D3"


def test_offline_answer_returns_citation(idx):
    a = offline_answer(idx, "Q1", "What is the customer concentration?")
    assert a.citations
    assert any(c.doc_id == "D1" for c in a.citations)
    assert 0.0 <= a.confidence <= 1.0


def test_unknown_question_returns_no_citation():
    idx = build_index([Document(doc_id="X", title="X", text="alpha beta gamma")])
    a = offline_answer(idx, "Q", "tell me about quantum chromodynamics")
    assert a.confidence == 0.0
    assert a.citations == []
