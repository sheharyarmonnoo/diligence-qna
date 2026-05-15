"""Lightweight retrieval over VDR docs. TF-IDF, no external deps."""

from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass

from .schema import Document

_WORD = re.compile(r"[a-z0-9]+")


def _tokens(text: str) -> list[str]:
    return _WORD.findall(text.lower())


@dataclass
class Index:
    docs: list[Document]
    df: Counter
    tf: list[Counter]
    n: int

    @property
    def vocab_size(self) -> int:
        return len(self.df)


def build_index(docs: list[Document]) -> Index:
    df: Counter = Counter()
    tf: list[Counter] = []
    for d in docs:
        toks = _tokens(d.text)
        c = Counter(toks)
        tf.append(c)
        for term in set(toks):
            df[term] += 1
    return Index(docs=list(docs), df=df, tf=tf, n=len(docs))


def _idf(idx: Index, term: str) -> float:
    return math.log((idx.n + 1) / (idx.df.get(term, 0) + 1)) + 1.0


def _snippet(text: str, terms: set[str], window: int = 220) -> str:
    lower = text.lower()
    best, best_pos = -1, 0
    for t in terms:
        i = lower.find(t)
        if i >= 0 and (best < 0 or i < best):
            best = i
    if best < 0:
        return text[:window]
    half = window // 2
    start = max(0, best - half)
    return text[start:start + window].strip()


def retrieve(idx: Index, query: str, *, k: int = 3) -> list[tuple[Document, float]]:
    q = _tokens(query)
    if not q:
        return []
    q_terms = set(q)
    scores: list[tuple[int, float]] = []
    for i, tf in enumerate(idx.tf):
        s = sum(tf.get(t, 0) * _idf(idx, t) for t in q)
        if s > 0:
            scores.append((i, s))
    scores.sort(key=lambda x: -x[1])
    return [(idx.docs[i], s) for i, s in scores[:k]]


def assemble_snippets(idx: Index, query: str, *, k: int = 3) -> list[tuple[Document, str, float]]:
    hits = retrieve(idx, query, k=k)
    terms = set(_tokens(query))
    return [(d, _snippet(d.text, terms), score) for d, score in hits]
