# ResearchRadar 🔭
### An Autonomous AI Research Agent & Multi-Turn Tutor for Tracking AI/ML Advancements

[![Status](https://img.shields.io/badge/status-active%20%7C%20production%20ready-brightgreen)](.)
[![Python](https://img.shields.io/badge/python-3.11+-blue)](.)
[![Backend](https://img.shields.io/badge/backend-FastAPI%20%7C%20Uvicorn-009688)](.)
[![Frontend](https://img.shields.io/badge/frontend-React%2018%20%7C%20TypeScript%20%7C%20TailwindCSS-61DAFB)](.)
[![LLM Support](https://img.shields.io/badge/LLM-Groq%20%7C%20Ollama%20%7C%20OpenAI%20API-orange)](.)
[![Vector DB](https://img.shields.io/badge/vector%20db-ChromaDB-purple)](.)
[![License](https://img.shields.io/badge/license-MIT-lightgrey)](.)

---

## Table of Contents

- [What is ResearchRadar?](#what-is-researchradar)
- [Key Features](#key-features)
- [Architecture Overview](#architecture-overview)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [System Components](#system-components)
  - [1. Data Ingestion & Enrichment Pipeline](#1-data-ingestion--enrichment-pipeline)
  - [2. Deduplication & Source Validation](#2-deduplication--source-validation)
  - [3. Storage & Three-Tier Audit Logging Layer](#3-storage--three-tier-audit-logging-layer)
  - [4. AI Summarization & Multi-Turn Tutor Agent](#4-ai-summarization--multi-turn-tutor-agent)
  - [5. FastAPI REST API Layer](#5-fastapi-rest-api-layer)
  - [6. Modern React + TypeScript Web Interface](#6-modern-react--typescript-web-interface)
  - [7. Automated Background Scheduler & Update Daemon](#7-automated-background-scheduler--update-daemon)
  - [8. Unified System Launcher](#8-unified-system-launcher)
- [Setup & Installation](#setup--installation)
- [Configuration](#configuration)
  - [Environment Variables (`.env`)](#environment-variables-env)
  - [Pipeline & Query Configuration (`config.yaml`)](#pipeline--query-configuration-configyaml)
- [Running ResearchRadar](#running-researchradar)
  - [One-Command Unified Launcher (Recommended)](#one-command-unified-launcher-recommended)
  - [Manual Service Startup](#manual-service-startup)
  - [CLI Mode](#cli-mode)
- [Testing](#testing)
- [Known Vulnerabilities & Mitigations](#known-vulnerabilities--mitigations)
- [Constraints & Design Principles](#constraints--design-principles)
- [Project Progress & Roadmap](#project-progress--roadmap)
- [Author & License](#author--license)

---

## What is ResearchRadar?

**ResearchRadar** is a production-grade, autonomous AI research tracking platform and interactive academic tutor. Built to solve research paper information overload, ResearchRadar continuously discovers, verifies, ingests, deduplicates, stores, summarizes, and monitors the latest preprints and breakthroughs in Artificial Intelligence and Machine Learning.

The system pulls exclusively from authoritative academic sources (**arXiv**, **Semantic Scholar**, **OpenAlex**), extracts text from research PDFs via PyMuPDF with size-gating constraints, generates structured 4-section syntheses via OpenAI-compatible LLMs (supporting **Groq**, local **Ollama**, **Together AI**, or **OpenAI**), and provides a **modern React 18 + TypeScript + Tailwind CSS interface** alongside a full **FastAPI REST API**.

In addition to autonomous discovery, ResearchRadar features an **Interactive AI Paper Tutor ("Ask Paper")**: a multi-turn conversational tutor strictly grounded in the stored paper content, abstract, and PDF excerpts. The tutor automatically briefs students on complex papers in plain language, maintains conversational history across turns, and strictly refuses to hallucinate information outside the document context.

---

## Key Features

| Capability | Description |
|---|---|
| 🔍 **Autonomous Ingestion** | Queries arXiv and Semantic Scholar on configurable cron schedules or on-demand via REST API/CLI. |
| 🛡️ **Multi-Stage Deduplication** | Rejects duplicates using exact arXiv ID matching, source allowlists, and semantic vector similarity (ChromaDB cosine distance threshold 0.97). |
| 📑 **PDF Extraction Gating** | Streams research PDFs with strict `HEAD` size checks (≤15 MB), 30s timeouts, and temporary file context managers. |
| 🤖 **Structured AI Summaries** | Synthesizes papers into 4 strict sections: problem solved, core method, key results, and broader impact. |
| 🧑‍🏫 **Interactive Paper Tutor** | Multi-turn conversational tutor with plain-language intro briefing (`/api/papers/{id}/intro`), contextual Q&A, and strict hallucination guardrails. |
| 🔄 **Update Detection & Refresh** | Detects version revisions (`v1` → `v2`) on arXiv, triggers diff-aware re-summarization, and refreshes citation counts via OpenAlex. |
| 📊 **Three-Tier Event & Audit Log** | Immutable event bus (`Event`), mutation audit triggers (`AuditLog`), pre-aggregated daily metrics (`MetricsDaily`), and run history tracking. |
| 💳 **Token Budget Tracking** | Enforces and tracks daily/monthly token limits against configured LLM quotas (`TokenUsage`). |
| 🖥️ **Modern Web Interface** | Full React 18 + TypeScript + Tailwind CSS application featuring a Landing Page, Live Dashboard, Paper Catalog, Paper Tutor, Query Tracker, Ingestion Pipeline Monitor, and PDF Uploader. |
| 🚀 **Unified System Launcher** | `start.py` coordinates backend, frontend, and daemon with port cleanup, health check polling, browser auto-launch, and graceful shutdown. |

---

## Architecture Overview

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                                   ResearchRadar 🔭                                     │
│                                                                                        │
│   ┌────────────────────────────────────────────────────────────────────────────────┐   │
│   │                              External Sources                                  │   │
│   │     arXiv API (preprints)   Semantic Scholar (enrichment)   OpenAlex (citations│   │
│   └──────────────────────────────────────┬─────────────────────────────────────────┘   │
│                                          │                                             │
│   ┌──────────────────────────────────────▼─────────────────────────────────────────┐   │
│   │                             Ingestion Engine                                  │   │
│   │   • arxiv_client.py  (XML Atom parser, Tenacity exponential retries)          │   │
│   │   • semantic_scholar_client.py & openalex_client.py (citation enrichment)     │   │
│   │   • pdf_extractor.py (PyMuPDF / fitz, 15MB size-gate, 30s timeout)             │   │
│   │   • dedup.py         (Exact match, 0.97 vector similarity, domain allowlist)   │   │
│   └──────────────────────────────────────┬─────────────────────────────────────────┘   │
│                                          │                                             │
│   ┌──────────────────────────────────────▼─────────────────────────────────────────┐   │
│   │                     Dual Storage & Audit Trail Layer                          │   │
│   │   SQLite (radar.db - WAL Mode)             ChromaDB Vector Store               │   │
│   │   ├── papers (metadata, text, summaries)   └── paper_embeddings               │   │
│   │   ├── run_logs (execution history)             (all-MiniLM-L6-v2 cosine)       │   │
│   │   ├── events (immutable pipeline event bus)                                    │   │
│   │   ├── audit_log (data mutation audit trail)                                    │   │
│   │   ├── metrics_daily (pre-aggregated analytics)                                 │   │
│   │   ├── token_usage (daily LLM quota budget)                                     │   │
│   │   └── saved_queries (topic search targets)                                     │   │
│   └──────────────────────────────────────┬─────────────────────────────────────────┘   │
│                                          │                                             │
│   ┌──────────────────────────────────────▼─────────────────────────────────────────┐   │
│   │                       Agent Intelligence Layer                                │   │
│   │   • OpenAI-compatible Client (Groq Llama 3/4 Scout / Local Ollama / Together)  │   │
│   │   • agent/summarizer.py: 4-section synthesis, report generator                 │   │
│   │   • Multi-Turn Grounded Paper Tutor with auto-introductory briefing            │   │
│   │   • repair_missing_summaries(): self-healing NULL summary recovery             │   │
│   └──────────────────────────────────────┬─────────────────────────────────────────┘   │
│                                          │                                             │
│   ┌──────────────────────────────────────▼─────────────────────────────────────────┐   │
│   │                         FastAPI REST API (:8000)                              │   │
│   │   ├── /api/stats          ── Live aggregate metrics & token usage              │   │
│   │   ├── /api/papers         ── Catalog query, detail & direct arXiv import       │   │
│   │   ├── /api/papers/{id}/intro ── Interactive Tutor auto-briefing                │   │
│   │   ├── /api/ask            ── Multi-turn grounded paper Q&A tutor               │   │
│   │   ├── /api/pipeline       ── Ingestion trigger, repair & step progress         │   │
│   │   ├── /api/queries        ── Saved query targets & search latency metrics      │   │
│   │   └── /api/upload         ── PDF upload queue & background extraction worker   │   │
│   └──────────────────────────────────────┬─────────────────────────────────────────┘   │
│                                          │                                             │
│   ┌──────────────────────────────────────▼─────────────────────────────────────────┐   │
│   │                 React 18 + TypeScript + Tailwind UI (:3000)                   │   │
│   │   ├── Landing Page        ── Feature highlights & direct navigation            │   │
│   │   ├── Dashboard           ── Ingestion graphs, token usage, real-time metrics  │   │
│   │   ├── Papers Directory    ── Filter by topic, search, preview, arXiv import    │   │
│   │   ├── Ask Paper Tutor     ── Multi-turn AI tutor chat, prompt chips, history   │   │
│   │   ├── Query Tracker       ── Tracked queries, daily hits, search latency       │   │
│   │   ├── Pipeline Control    ── 4-phase progress banner, logs, repair trigger     │   │
│   │   └── PDF Upload          ── Drag-and-drop research paper ingestion            │   │
│   └───────────────────────────────────────────────────────────────────────────────┘   │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## Tech Stack

| Layer | Technology | Role & Purpose |
|---|---|---|
| **Backend Framework** | [FastAPI](https://fastapi.tiangolo.com/) + [Uvicorn](https://www.uvicorn.org/) | High-performance asynchronous REST API backend. |
| **Frontend Framework** | [React 18](https://react.dev/) + [TypeScript](https://www.typescriptlang.org/) | Type-safe, component-driven user interface. |
| **Styling** | [Tailwind CSS 3](https://tailwindcss.com/) | Modern, responsive utility-first design system. |
| **Language** | Python 3.11+ | Core data processing, ML client, and pipeline orchestration. |
| **LLM Runtime** | OpenAI-compatible SDK ([Groq](https://groq.com/), [Ollama](https://ollama.com/), Together AI, OpenAI) | Ultra-fast inference with fallback and budget tracking. |
| **Vector Storage** | [ChromaDB](https://www.trychroma.com/) (Persistent Client & Server Mode) | Embedded / server vector store with cosine similarity matching. |
| **Embeddings** | `all-MiniLM-L6-v2` (`sentence-transformers`) | Fast, local 384-dimensional dense semantic embeddings. |
| **Relational DB** | SQLite (WAL Mode) + [SQLAlchemy ORM](https://www.sqlalchemy.org/) | Concurrent ACID storage for papers, events, audit logs, and metrics. |
| **Data Sources** | [arXiv API](https://arxiv.org/help/api), [Semantic Scholar](https://www.semanticscholar.org/product/api), [OpenAlex](https://openalex.org/) | Authoritative preprint search and citation enrichment. |
| **PDF Extraction** | [PyMuPDF (`fitz`)](https://pymupdf.readthedocs.io/) | Fast PDF streaming and text extraction with size limits. |
| **Scheduler** | [APScheduler](https://apscheduler.readthedocs.io/) | Background cron daemon for daily discovery and weekly updates. |
| **Retry & Resilience** | [Tenacity](https://tenacity.readthedocs.io/) | Exponential backoff for network requests and API rate limits. |
| **Testing** | [Pytest](https://docs.pytest.org/) + [Playwright](https://playwright.dev/) | Unit test suite and automated End-to-End browser UI verification. |

---

## Project Structure

```
research-radar/
├── agent/                          # Intelligence & LLM layer
│   ├── __init__.py
│   └── summarizer.py               # SummarizationAgent: 4-part summary, grounded tutor, repair
├── api/                            # FastAPI REST API backend
│   ├── __init__.py
│   └── server.py                   # API routes: stats, papers, ask, pipeline, queries, upload
├── deploy/                         # Production deployment files
│   └── docker-compose.yml          # Container configuration
├── frontend/                       # React 18 + TypeScript + Tailwind web application
│   ├── package.json                # Frontend dependencies
│   ├── tailwind.config.js          # Tailwind theme configuration
│   ├── tsconfig.json               # TypeScript compiler config
│   ├── public/                     # Static assets and index.html
│   └── src/
│       ├── App.tsx                 # Route definitions
│       ├── index.css               # Global styles & Tailwind directives
│       ├── components/
│       │   └── Layout.tsx          # Responsive navigation sidebar & top header
│       └── pages/
│           ├── LandingPage.tsx     # Product overview & entrance portal
│           ├── Dashboard.tsx       # Live metric cards, token tracking & ingestion charts
│           ├── PapersList.tsx      # Paper catalog, live filters, details drawer & arXiv import
│           ├── AskPaper.tsx        # Multi-turn grounded AI research paper tutor
│           ├── Queries.tsx         # Tracked topic queries, hit counters & latency metrics
│           ├── Pipeline.tsx        # Ingestion execution banner, step tracker & run logs
│           └── UploadPaper.tsx     # Direct PDF upload with asynchronous extraction queue
├── ingestion/                      # Data discovery, extraction & validation
│   ├── __init__.py
│   ├── arxiv_client.py             # arXiv API query client with XML parsing & retry
│   ├── semantic_scholar_client.py  # Semantic Scholar enrichment client
│   ├── openalex_client.py          # OpenAlex API client for citation tracking
│   ├── pdf_extractor.py            # PyMuPDF extractor with 15MB size-gate & 30s timeout
│   ├── dedup.py                    # Deduplication engine (exact ID, 0.97 similarity, URL check)
│   ├── pipeline.py                 # Core ingestion orchestration loop
│   ├── scheduler.py                # APScheduler daemon (daily ingest, weekly update)
│   └── updater.py                  # arXiv version change detector & citation refresh
├── interface/                      # Legacy / alternative UI
│   ├── __init__.py
│   └── app.py                      # Standalone Streamlit application
├── storage/                        # Persistence and audit logging layer
│   ├── __init__.py
│   ├── models.py                   # SQLAlchemy ORM models (Paper, Event, AuditLog, etc.)
│   ├── manager.py                  # StorageManager: CRUD, ChromaDB indexing, run logs
│   ├── log_manager.py              # LogManager: high-level analytics & lifecycle paper tracing
│   └── migrations/                 # Schema migrations and SQL audit triggers
├── tests/                          # Test suites
│   ├── test_api.py                 # FastAPI endpoint tests
│   ├── test_dedup.py               # Deduplication & source validation tests
│   ├── test_event_emission.py      # Event bus & audit trigger tests
│   ├── test_groq.py                # Standalone LLM connectivity verification
│   ├── test_launcher.py            # start.py launcher argument parsing tests
│   ├── test_pipeline_history.py    # Run log tracking & orphaned run cleanup tests
│   ├── test_storage_manager.py     # SQLite & ChromaDB CRUD tests
│   ├── test_summarizer.py          # Summarization & error handling tests
│   └── ui/                         # Playwright E2E UI test suite
│       ├── conftest.py             # Browser fixtures & base URL setup
│       ├── test_dashboard.py       # Dashboard metrics & chart tests
│       ├── test_browse.py          # Paper browsing & detail drawer tests
│       ├── test_ask.py             # Paper Tutor chat & prompt chip tests
│       ├── test_pipeline.py        # Pipeline execution & history tests
│       ├── test_integration.py     # End-to-end user journey tests
│       └── test_ui_refinements.py  # UI refinements & interaction tests
├── utils/                          # Common utilities
│   ├── env_check.py                # Fail-fast startup environment validator
│   ├── event_bus.py                # Singleton EventBus for structured telemetry
│   └── logger.py                   # Rotating file and console logger
├── config.yaml                     # Search topics and pipeline parameters
├── .env.example                    # Environment variable template
├── requirements.txt                # Python backend dependencies
├── start.py                        # Unified launcher script for all services
├── start.sh                        # Bash startup helper
├── main.py                         # CLI entrypoint for headless pipeline execution
└── README.md                       # Complete project documentation
```

---

## System Components

### 1. Data Ingestion & Enrichment Pipeline
- **arXiv Querying:** `ArxivClient` searches arXiv via Atom XML with namespace-aware parsing, extracting clean arXiv IDs, version numbers, titles, author lists, abstracts, categories, and PDF URLs.
- **Resilience:** Built-in `tenacity` retry with exponential backoff (`min=4s`, `max=30s`) and polite rate-limit delays.
- **Enrichment:** `SemanticScholarClient` and `OpenAlexClient` enrich papers with citation counts and TLDR summaries without blocking execution if external APIs are unavailable.
- **PDF Extraction:** `PDFExtractor` performs a `HEAD` request to verify the file is under 15 MB before downloading, extracts text from the first 2 pages (capped at 3,000 characters), and cleans up temporary files safely.

### 2. Deduplication & Source Validation
- **Exact ID Check:** Immediate check against stored arXiv IDs in SQLite.
- **Domain Allowlist:** Validates that URLs originate strictly from approved domains (`arxiv.org`, `semanticscholar.org`, `ar5iv.labs.arxiv.org`).
- **Semantic Vector Similarity:** Computes dense vector embeddings using `all-MiniLM-L6-v2` and queries ChromaDB. Any paper with cosine distance `< (1 - 0.97) = 0.03` is flagged as a semantic duplicate and rejected.
- **Freshness Check:** Papers published more than 2 years ago are flagged as `is_archival=True`.

### 3. Storage & Three-Tier Audit Logging Layer
- **SQLite (WAL Mode):** High-concurrency relational storage with Write-Ahead Logging (`PRAGMA journal_mode=WAL`).
- **ChromaDB:** Vector store maintaining cosine-distance index for semantic search and deduping.
- **Three-Tier Logging Architecture:**
  1. `Event`: Immutable event log capturing pipeline events (`paper_discovered`, `paper_deduplicated`, `summary_generated`, `run_completed`, `run_failed`) with correlation IDs and severity tags.
  2. `AuditLog`: State mutation tracking recording changes to fields, entity types, and timestamps.
  3. `MetricsDaily`: Pre-aggregated daily statistics for fast dashboard rendering.
- **Token Budgeting:** Tracks daily token consumption against `LLM_DAILY_TOKEN_LIMIT` in the `TokenUsage` table.

### 4. AI Summarization & Multi-Turn Tutor Agent
- **Summarization (`summarize_paper`):** Produces a standardized 4-part summary:
  1. *What problem does this paper solve?* (2 sentences)
  2. *What is the core method or contribution?* (3 sentences)
  3. *What are the key results?* (2 sentences)
  4. *Why does this matter for AI research?* (1 sentence)
- **Interactive Tutor (`explain_paper` & `tutor_intro`):**
  - Multi-turn conversation maintaining up to 10 context turns.
  - Automatically briefs learners on the paper when opened (`/api/papers/{arxiv_id}/intro`).
  - Strict grounding: answers strictly from the stored abstract, summary, and PDF text. Refuses out-of-context queries with *"This information is not in the stored paper content."*
- **Self-Healing Repair (`repair_missing_summaries`):** Scans for papers with `summary IS NULL` (e.g. following an LLM timeout) and regenerates summaries.

### 5. FastAPI REST API Layer
Exposes asynchronous endpoints at `http://localhost:8000`:
- `GET /api/stats` — Overall statistics (papers, summaries, weekly count, monthly tokens, 14-day history).
- `GET /api/papers` & `GET /api/papers/{arxiv_id}` — Paper catalog and detail retrieval.
- `GET /api/search?q={query}` — Hybrid semantic vector search with SQL fallback.
- `POST /api/papers/{arxiv_id}/intro` — Generate tutor introductory overview.
- `POST /api/ask` — Multi-turn conversational Q&A with grounded tutor.
- `POST /api/arxiv/search` & `POST /api/arxiv/ingest` — Search arXiv live and import preprints directly.
- `POST /api/upload` — Multipart PDF upload into background extraction and summarization workers.
- `GET /api/pipeline` & `POST /api/pipeline/run` — Pipeline status and manual ingestion trigger.
- `POST /api/pipeline/repair` — Trigger background repair of unsummarized papers.
- `GET /api/pipeline/history` & `GET /api/pipeline/progress/{run_id}` — Real-time execution tracking.
- `GET /api/queries` & `POST /api/queries` — Manage tracked search queries and view search latency.

### 6. Modern React + TypeScript Web Interface
Built with React 18, TypeScript, and Tailwind CSS at `http://localhost:3000`:
- **Landing Page (`/`):** Clean overview of capabilities, hero metrics, and quick action buttons.
- **Live Dashboard (`/dashboard`):** Real-time counters, daily ingestion chart, token quota meter, and recent activity log.
- **Paper Directory (`/papers`):** Instant search, topic category pills, summary status badges, detailed paper modal, and direct arXiv lookup modal.
- **Ask Paper Tutor (`/ask`):** Multi-turn chat interface with paper selector, suggestion chips, message history, and grounded tutor responses.
- **Query Tracker (`/queries`):** Tracked topic management with live daily hit counts and vector latency metrics.
- **Pipeline Orchestrator (`/pipeline`):** 4-stage pipeline execution view ("Starting Ingestion...", "Running Ingestion Pipeline...", "Checking for Updates...", "Completed"), execution status banner with timestamp, repair missing summaries trigger, and run history table.
- **PDF Upload (`/upload`):** Drag-and-drop research paper upload with processing status.

### 7. Automated Background Scheduler & Update Daemon
- Managed by `ingestion/scheduler.py` via APScheduler.
- **Daily Ingest:** Automatically executes search, deduplication, PDF extraction, summarization, and daily report generation at `08:00`.
- **Weekly Update:** Automatically checks arXiv for version updates (`v1` → `v2`) and refreshes citation counts at `09:00` every Sunday.
- **Graceful Shutdown:** Intercepts `SIGINT` and `SIGTERM` signals, completing in-flight paper processing before shutting down.

### 8. Unified System Launcher
- `start.py` provides a single entrypoint:
  - Resolves virtual environment Python automatically.
  - Detects and clears occupied ports (`8000`, `3000`).
  - Launches FastAPI backend, React frontend, and scheduler daemon in parallel.
  - Polls health endpoints (`/api/stats` and `http://localhost:3000`) before opening the browser.
  - Cleanly catches Ctrl+C to terminate all background child processes.

---

## Setup & Installation

### Prerequisites
- **Python 3.11+**
- **Node.js 18+** & **npm**
- **LLM Provider API Key:**
  - Recommended (Free & Fast): [Groq Cloud](https://console.groq.com/keys)
  - Or local [Ollama](https://ollama.com/) with any instruction model (e.g., `qwen2.5:7b`, `llama3.2`)
  - Or [Together AI](https://api.together.xyz/) / [OpenAI](https://platform.openai.com/)

### Step 1: Clone Repository & Set Up Virtual Environment

```bash
git clone https://github.com/YOUR_USERNAME/research-radar.git
cd research-radar

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate        # On Windows: .venv\Scripts\activate

# Install Python backend dependencies
pip install -r requirements.txt
```

### Step 2: Install Frontend Dependencies

```bash
cd frontend
npm install
cd ..
```

---

## Configuration

### Environment Variables (`.env`)

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Edit `.env` to configure your LLM provider:

```bash
# === REQUIRED — Application will fail-fast without these ===
LLM_MODEL=meta-llama/llama-4-scout-17b-16e-instruct
LLM_BASE_URL=https://api.groq.com/openai/v1
LLM_API_KEY=gsk_your_groq_api_key_here

# Daily token usage budget
LLM_DAILY_TOKEN_LIMIT=100000

# === OPTIONAL — Academic enrichment & vector storage ===
SEMANTIC_SCHOLAR_API_KEY=your_optional_s2_key
CHROMA_HOST=localhost
CHROMA_PORT=8001

# === ALTERNATIVE: Local Ollama Configuration ===
# LLM_MODEL=qwen2.5:7b
# LLM_BASE_URL=http://localhost:11434/v1
# LLM_API_KEY=ollama
```

### Pipeline & Query Configuration (`config.yaml`)

Edit `config.yaml` to specify default discovery queries and thresholds:

```yaml
queries:
  - "deep learning"
  - "machine learning"
  - "reinforcement learning"
  - "large language models"

pipeline:
  max_results_per_query: 5
  since_days: 7
  pdf_max_pages: 2
  pdf_max_chars: 3000

deduplication:
  semantic_similarity_threshold: 0.97   # Cosine similarity cutoff
  archival_age_years: 2                 # Flag papers > 2 years as archival
```

---

## Running ResearchRadar

### One-Command Unified Launcher (Recommended)

Run the unified launcher from the project root:

```bash
python start.py
```

This will automatically:
1. Ensure execution within `.venv`.
2. Free ports `8000` (FastAPI) and `3000` (React) if occupied.
3. Start the FastAPI backend server (`http://localhost:8000`).
4. Start the React frontend server (`http://localhost:3000`).
5. Start the background scheduler daemon.
6. Verify service health and automatically open the application in your default web browser.
7. Gracefully stop all child processes upon pressing `Ctrl+C`.

#### Launcher Flags:
```bash
python start.py --help
# Options:
#   --no-backend       Disable FastAPI server
#   --no-frontend      Disable React server
#   --no-daemon        Disable scheduler daemon
#   --no-open          Do not automatically open browser
#   --port-backend     Set backend port (default: 8000)
#   --port-frontend    Set frontend port (default: 3000)
#   --test-ui          Run Playwright UI tests after startup and exit
#   --deploy           Run ChromaDB server and migrations in production mode
```

---

### Manual Service Startup

If you prefer running services in separate terminals:

```bash
# Terminal 1: FastAPI Backend
source .venv/bin/activate
uvicorn api.server:app --host 0.0.0.0 --port 8000 --reload

# Terminal 2: React Frontend
cd frontend
npm start

# Terminal 3: Scheduler Daemon
source .venv/bin/activate
python main.py --daemon
```

---

### CLI Mode

ResearchRadar provides dedicated CLI commands for headless operation and maintenance:

```bash
# Run full ingestion, summarization, and save daily report (reports/YYYY-MM-DD.md)
python main.py --run-now

# Check for paper revisions on arXiv and refresh citation counts
python main.py --check-updates

# Repair any papers with missing/NULL summaries
python main.py --repair

# Start the automated scheduler daemon
python main.py --daemon
```

---

## Testing

ResearchRadar includes both backend unit tests and automated browser tests:

```bash
# Run all backend unit tests (storage, dedup, event bus, summarizer, API)
pytest tests/ -k "not ui" -v

# Run Playwright End-to-End browser UI tests
pytest tests/ui/ -v

# Or run automated UI validation via the launcher
python start.py --test-ui
```

---

## Known Vulnerabilities & Mitigations

| Severity | Category | Risk / Failure Mode | Built-in Mitigation |
|---|---|---|---|
| 🔴 **Critical** | **Security** | Accidental commit of API keys | Strict `.gitignore` enforcing `.env` exclusion + pre-commit hook (`gitleaks`). |
| 🔴 **Critical** | **Security** | Startup with missing keys causing deep crashes | `utils/env_check.py` fail-fast validation before loading application modules. |
| 🔴 **Critical** | **Security** | Prompt injection via Tutor user queries | `sanitise_question()` strips injection characters (`&<>{}\[\]\``) and caps input at 500 chars. |
| 🟠 **High** | **Data Integrity** | SQLite file lock under concurrent API & ingestion load | SQLite WAL mode (`PRAGMA journal_mode=WAL`) enabled on engine connection. |
| 🟠 **High** | **Architecture** | Process overlap in background scheduler | APScheduler configured with `max_instances=1` and dedicated daemon execution. |
| 🟠 **High** | **State Management** | Pipeline stuck in RUNNING after sudden restart | `storage.cleanup_orphaned_runs()` resets hanging in-flight runs to `FAILED` at startup. |
| 🟡 **Medium** | **Network** | PDF download hangs or triggers OOM | `HEAD` request gate (skips >15 MB), 30s timeout, and PyMuPDF 2-page extraction cap. |
| 🟡 **Medium** | **Network** | External arXiv / S2 temporary API failure | Tenacity exponential backoff retries (`min=4s, max=30s`) and non-blocking S2 fallback. |
| 🟡 **Medium** | **Deduplication** | Over-aggressive semantic duplicate rejection | Similarity threshold tuned to 0.97 cosine similarity, preventing false-positive rejections. |
| 🟡 **Medium** | **LLM Reliability** | Incomplete batch summarization on LLM failure | `repair_missing_summaries()` CLI command and UI button to heal NULL summaries. |

---

## Constraints & Design Principles

1. **Academic Grounding:** The Tutor agent (`explain_paper`) strictly answers from stored paper text, abstracts, and summaries. It explicitly flags missing details rather than hallucinating.
2. **Quality & Deduplication:** Every paper passes exact ID matching, URL allowlist validation, and semantic vector similarity checks prior to insertion.
3. **Auditability & Observability:** Every pipeline event is emitted as a structured, immutable event with a correlation ID, and all state mutations are recorded via audit triggers.
4. **Local & Cloud Flexibility:** Standardized OpenAI-compatible API interface allows seamless transitions between local zero-cost models (Ollama) and high-speed cloud providers (Groq, Together).
5. **Clean Recovery:** If a service crash interrupts an ingestion, orphaned runs are safely marked as failed upon restart, and missing summaries can be repaired with a single click.

---

## Project Progress & Roadmap

### Core Build Phases
- [x] **Phase 1 — Foundation & Storage Schema:** SQLite WAL, SQLAlchemy ORM, ChromaDB vector collection, logger.
- [x] **Phase 2 — Ingestion Pipeline:** arXiv client, XML namespace handling, Semantic Scholar & OpenAlex clients, PDF extraction with size gating.
- [x] **Phase 3 — Deduplication & Validation:** Exact match, 0.97 vector similarity check, source URL allowlist, input sanitization.
- [x] **Phase 4 — Summarization & Explanation:** 4-section structured synthesis, daily report generator, self-healing summary repair.
- [x] **Phase 5 — Update Detection & Refresh:** arXiv version checker (`v1` → `v2`), citation count refresh, graceful signal handlers.
- [x] **Phase 6 — Scheduling & Multi-Process Architecture:** APScheduler daemon, CLI tools, and background job synchronization.
- [x] **Phase 7 — Enterprise API & Telemetry:** FastAPI REST API backend, three-tier EventBus, audit log triggers, token budgeting.
- [x] **Phase 8 — Modern React Web Application:** React 18 + TypeScript + Tailwind UI (Dashboard, Catalog, Tutor, Queries, Pipeline, Upload).
- [x] **Phase 9 — Multi-Turn AI Paper Tutor:** Grounded conversational tutor with auto-intro briefings, context memory, and question chips.
- [x] **Phase 10 — Unified Launcher & Testing:** `start.py` system launcher and Playwright E2E browser test suite.

### Future Roadmap
- [ ] **PostgreSQL Migration:** Optional PostgreSQL adapter for high-volume multi-user enterprise deployments.
- [ ] **Multi-Venue Expansion:** Connectors for OpenReview (NeurIPS, ICLR, ICML) and IEEE Xplore.
- [ ] **Citation Graph Visualization:** Interactive node-link graph showing citation networks across stored papers.
- [ ] **Custom Alerts & RSS Feeds:** Email notifications and RSS feeds for tracked research query alerts.

---

## Author & License

Built with precision for AI/ML researchers, students, and practitioners.

Distributed under the **MIT License**. See `LICENSE` for details.
