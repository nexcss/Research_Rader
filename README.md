# ResearchRadar 🔭
### An Autonomous AI Research Agent for Tracking AI/ML Advancements

[![Status](https://img.shields.io/badge/status-in_development-yellow)](.)
[![Python](https://img.shields.io/badge/python-3.11+-blue)](.)
[![LLM](https://img.shields.io/badge/LLM-OpenAI API%20%7C%20batiai%2Fgemma4--e2b%3Aq4-green)](.)
[![License](https://img.shields.io/badge/license-MIT-lightgrey)](.)

---

## Table of Contents

- [What is ResearchRadar?](#what-is-researchradar)
- [What It Does](#what-it-does)
- [Architecture Overview](#architecture-overview)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Build Roadmap](#build-roadmap)
  - [Phase 1 — Foundation & Storage Schema](#phase-1--foundation--storage-schema)
  - [Phase 2 — Ingestion Pipeline](#phase-2--ingestion-pipeline)
  - [Phase 3 — Deduplication & Validation Engine](#phase-3--deduplication--validation-engine)
  - [Phase 4 — Summarization & Explanation Layer](#phase-4--summarization--explanation-layer)
  - [Phase 5 — Update Detection & Refresh Mechanism](#phase-5--update-detection--refresh-mechanism)
  - [Phase 6 — Scheduling, Interface & Query Layer](#phase-6--scheduling-interface--query-layer)
- [Setup & Installation](#setup--installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Constraints & Design Principles](#constraints--design-principles)
- [Current Progress](#current-progress)
- [Roadmap & Future Work](#roadmap--future-work)
- [Author](#author)

---

## What is ResearchRadar?

ResearchRadar is a fully autonomous AI-powered research agent built by a 3rd-year AI/ML research student. Its purpose is to continuously discover, validate, store, summarize, and monitor the latest research papers and advancements in the field of Artificial Intelligence and Machine Learning.

The agent pulls exclusively from authoritative academic sources (arXiv, Semantic Scholar), runs entirely on a local LLM via OpenAI API (no paid API required), and exposes a clean Streamlit interface for browsing papers, reading summaries, and asking natural language questions grounded strictly in stored paper content.

**Definition of "complete":** The agent autonomously finds new AI/ML papers on a schedule, deduplicates them against its existing database, generates structured summaries using a local LLM, detects when papers release new versions, and answers grounded questions through a working web UI — all without human intervention between runs.

---

## What It Does

| Capability | Description |
|---|---|
| **Search** | Queries arXiv and Semantic Scholar for the latest AI/ML papers |
| **Scrape & Extract** | Pulls PDF content (first 2 pages) for deeper summarization context |
| **Deduplicate** | Prevents duplicates via exact ID matching and semantic vector similarity |
| **Summarize** | Generates structured 4-section summaries using a local Gemma model |
| **Explain** | Answers natural language questions about any stored paper, grounded in stored content only |
| **Monitor Updates** | Detects new arXiv versions of stored papers and refreshes their summaries |
| **Report** | Produces a Markdown run report after every pipeline execution |
| **Schedule** | Runs automatically — daily for new papers, weekly for update checks |
| **Query** | Semantic search across all stored papers using natural language |

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                        ResearchRadar                            │
│                                                                 │
│  ┌──────────────┐    ┌───────────────┐    ┌─────────────────┐  │
│  │   Sources     │    │  Ingestion    │    │   Validation    │  │
│  │               │    │   Pipeline    │    │   & Dedup       │  │
│  │  arXiv API   │───▶│  arxiv_client │───▶│  dedup.py       │  │
│  │  Semantic    │    │  ss_client    │    │  - exact match  │  │
│  │  Scholar API │    │  pdf_extract  │    │  - vector sim   │  │
│  └──────────────┘    └───────────────┘    │  - source valid │  │
│                                           └────────┬────────┘  │
│                                                    │           │
│  ┌──────────────────────────────────────────────── ▼ ────────┐ │
│  │                    Storage Layer                           │ │
│  │                                                            │ │
│  │   SQLite (radar.db)              ChromaDB                  │ │
│  │   ┌──────────────┐          ┌──────────────────┐          │ │
│  │   │ papers       │          │ paper_embeddings  │          │ │
│  │   │ run_logs     │          │ (cosine distance) │          │ │
│  │   └──────────────┘          └──────────────────┘          │ │
│  └────────────────────────────────────────────────────────────┘ │
│                                    │                            │
│  ┌─────────────────────────────────▼──────────────────────────┐ │
│  │                    Agent Layer                              │ │
│  │                                                             │ │
│  │   OpenAI API (local)  ──▶  batiai/gemma4-e2b:q4                │ │
│  │   summarizer.py   ──▶  summarize / explain / report        │ │
│  └─────────────────────────────────────────────────────────────┘ │
│                                    │                            │
│  ┌─────────────────────────────────▼──────────────────────────┐ │
│  │                   Interface Layer                           │ │
│  │                                                             │ │
│  │   Streamlit App                APScheduler                 │ │
│  │   - Dashboard                  - Daily: ingest             │ │
│  │   - Browse Papers              - Weekly: update check      │ │
│  │   - Ask a Paper                                            │ │
│  │   - Run Now                                                │ │
│  └─────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
```

---

## Tech Stack

| Layer | Tool | Reason |
|---|---|---|
| **Language** | Python 3.11+ | Ecosystem fit for ML/AI tooling |
| **LLM Runtime** | [OpenAI API](https://ollama.com/) | Local inference, no API cost |
| **LLM Model** | `batiai/gemma4-e2b:q4` | Efficient Q4-quantized model, runs on consumer hardware |
| **Primary Search** | [arXiv API](https://arxiv.org/help/api) | Free, structured, versioned, canonical AI preprint source |
| **Cross-Reference** | [Semantic Scholar API](https://api.semanticscholar.org/) | Citation counts, metadata validation |
| **PDF Extraction** | [PyMuPDF (fitz)](https://pymupdf.readthedocs.io/) | Fastest, most reliable PDF parser for research papers |
| **SQL Storage** | SQLite + SQLAlchemy ORM | Zero infrastructure, upgrade path to Postgres later |
| **Vector Storage** | [ChromaDB](https://www.trychroma.com/) | Local, no server needed, Python-native, cosine similarity |
| **Embeddings** | ChromaDB default (`all-MiniLM-L6-v2`) | Local, fast enough for dedup, no API calls required |
| **Scheduler** | [APScheduler](https://apscheduler.readthedocs.io/) | In-process scheduling, no external cron needed |
| **Interface** | [Streamlit](https://streamlit.io/) | Fast to build, Python-native, excellent for data apps |
| **Config** | YAML + python-dotenv | Clean separation of secrets and configuration |

---

## Project Structure

```
research-radar/
│
├── ingestion/                  # Data collection and validation
│   ├── __init__.py
│   ├── arxiv_client.py         # arXiv API wrapper
│   ├── semantic_scholar_client.py  # Semantic Scholar API wrapper
│   ├── pdf_extractor.py        # PDF download and text extraction
│   ├── pipeline.py             # Main ingestion orchestrator
│   ├── dedup.py                # Deduplication and validation engine
│   └── scheduler.py            # APScheduler job definitions
│
├── storage/                    # Database layer
│   ├── __init__.py
│   ├── models.py               # SQLAlchemy ORM table definitions
│   ├── manager.py              # StorageManager class (upsert, query, log)
│   └── radar.db                # SQLite database (git-ignored)
│
├── agent/                      # LLM-powered intelligence layer
│   ├── __init__.py
│   └── summarizer.py           # SummarizationAgent — summarize, explain, report
│
├── interface/                  # User-facing layer
│   ├── __init__.py
│   └── app.py                  # Streamlit web application
│
├── tests/                      # Unit and integration tests
│   ├── test_dedup.py
│   ├── test_storage.py
│   ├── test_ingestion.py
│   └── test_summarizer.py
│
├── reports/                    # Auto-generated run reports (Markdown)
│   └── YYYY-MM-DD.md           # One file per run
│
├── chroma_store/               # ChromaDB persistent storage (git-ignored)
│
├── config.yaml                 # Search queries and pipeline settings
├── .env                        # Secrets — never commit this
├── .env.example                # Template for .env
├── requirements.txt
├── main.py                     # CLI entrypoint
└── README.md
```

