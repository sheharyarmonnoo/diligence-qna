"""CLI: python -m diligence_qna examples/vdr.json"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .agent import offline_answer
from .core import build_index
from .schema import Document, QALog, Question


def main() -> int:
    ap = argparse.ArgumentParser(prog="diligence-qna")
    ap.add_argument("inputs", type=Path, help="VDR + questions JSON")
    ap.add_argument("--out", type=Path, default=Path("out"))
    args = ap.parse_args()

    raw = json.loads(args.inputs.read_text(encoding="utf-8"))
    docs = [Document.model_validate(d) for d in raw["documents"]]
    questions = [Question.model_validate(q) for q in raw["questions"]]
    idx = build_index(docs)

    answers = [offline_answer(idx, q.qid, q.text) for q in questions]
    covered = sum(1 for a in answers if a.citations)
    log = QALog(answers=answers, coverage_pct=covered / len(questions) if questions else 0.0)

    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "qa_log.json").write_text(log.model_dump_json(indent=2), encoding="utf-8")
    md = "# Diligence Q&A Log\n\n"
    for a in answers:
        md += f"## {a.qid} — {a.question}\n\n{a.answer_text}\n\n"
        for c in a.citations:
            md += f"> [{c.doc_id}] {c.title}: {c.snippet}\n\n"
    (args.out / "qa_log.md").write_text(md, encoding="utf-8")

    print(f"Indexed   : {len(docs)} docs")
    print(f"Answered  : {len(answers)} questions")
    print(f"Coverage  : {log.coverage_pct:.0%}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
