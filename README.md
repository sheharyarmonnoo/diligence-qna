<p align="center">
  <img src=".github/assets/hero.svg" alt="Diligence Q&A" width="100%"/>
</p>

<p align="center">
  <a href="https://github.com/sheharyarmonnoo/diligence-qna/actions/workflows/ci.yml"><img alt="ci" src="https://img.shields.io/github/actions/workflow/status/sheharyarmonnoo/diligence-qna/ci.yml?branch=main&style=for-the-badge&label=CI&color=0a0a0a"></a>
  <a href="LICENSE"><img alt="license" src="https://img.shields.io/badge/LICENSE-MIT-ff4d2e?style=for-the-badge"></a>
  <img alt="python" src="https://img.shields.io/badge/PYTHON-3.11%2B-0a0a0a?style=for-the-badge">
  <a href="https://p-portfolio-sigma.vercel.app"><img alt="made by" src="https://img.shields.io/badge/MADE%20BY-SHEHARYAR%20MONNOO-0a0a0a?style=for-the-badge"></a>
</p>

<h1 align="center">Diligence Q&A</h1>

<p align="center"><strong>VDR docs → buyer Q&A agent with source-document citations.</strong></p>

<p align="center">
  <code>finance-ai-labs</code> &middot; <code>Sell-side diligence</code>
</p>

---

## The problem

> Buyer Q&A in a sell-side process can run 400+ items. Most answers are already in the VDR.
> An agent should pre-draft the answer and cite the doc. The deal team should be reviewing and releasing.

## What it does

- VDR ingest (PDF / DOCX / XLSX)
- Chunk + embed for retrieval
- Q&A agent with strict citation discipline
- Confidence + redact-flag per answer
- Q&A log export in standard sell-side format

## Architecture

```mermaid
flowchart LR
  VDR[VDR docs] --> I[Ingest + chunk]
  I --> E[(Embedding store)]
  Q[Buyer question] --> R[Retriever]
  E --> R
  R --> A[Answer agent]
  A --> C[Citations]
  A --> OUT[Q&A log]
```

## Quickstart

```bash
git clone https://github.com/sheharyarmonnoo/diligence-qna.git
cd diligence-qna && pip install -e ".[dev]"
python -m diligence_qna ingest examples/vdr/
python -m diligence_qna ask "What's the customer concentration?"
```

Set your LLM key in `.env`:

```bash
cp .env.example .env
# OPENAI_API_KEY=sk-...    (or ANTHROPIC_API_KEY)
```

## Sample output

See [`examples/`](examples/) for sample inputs and expected outputs. Run:

```bash
python -m diligence_qna examples/sample.json
```

## Project layout

```
src/diligence_qna/        package
examples/            sample inputs + expected outputs
tests/               pytest
docs/                deeper notes
.github/             CI + assets
```

## Roadmap

- [ ] Multi-tenant input adapters
- [ ] Provider-agnostic prompt registry
- [ ] Streamlit dashboard
- [ ] Audit-trail export

## Why this exists

This repo is part of [`finance-ai-labs`](https://github.com/sheharyarmonnoo/finance-ai-labs) — a set of agentic-AI products
covering the workflows a PE-backed CFO actually owns: M&A underwriting, GL automation, payor analytics, covenant
compliance, 13-week cash, board reporting, and the rest of the operating cadence. The agents do the mechanics. The CFO
keeps the judgment.

## Built by

[**Sheharyar Monnoo**](https://p-portfolio-sigma.vercel.app) — Director of Finance at a PE-backed healthcare platform.
Building the finance operating system for the next-decade CFO.

[Portfolio](https://p-portfolio-sigma.vercel.app) · [LinkedIn](https://www.linkedin.com/in/sheharyarm/) · [Book a call](https://p-portfolio-sigma.vercel.app)

---

<p align="center"><sub>MIT licensed · Built with pydantic, openpyxl, and a homegrown agentic loop — no framework magic.</sub></p>
