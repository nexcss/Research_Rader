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
- [Deployment Guide](#deployment-guide)
- [Known Vulnerabilities & Mitigations](#known-vulnerabilities--mitigations)
- [Constraints & Design Principles](#constraints--design-principles)
- [Current Progress](#current-progress)
- [Roadmap & Future Work](#roadmap--future-work)
- [Author](#author)

---

## What is ResearchRadar?

ResearchRadar is a fully autonomous AI-powered research agent built by a 3rd-year AI/ML research student. Its purpose is to continuously discover, validate, store, summarize, and monitor the latest research papers and advancements in the field of Artificial Intelligence and Machine Learning.

The agent pulls exclusively from authoritative academic sources (arXiv, Semantic Scholar), runs entirely on a local LLM via OpenAI API (no paid API required), and exposes a Streamlit web interface for browsing papers, reading summaries, and asking natural language questions grounded strictly in stored paper content.

**Definition of "complete":** The agent autonomously finds new AI/ML papers on a schedule, deduplicates them against its existing database, generates structured summaries using a local LLM, detects when papers release new versions, and answers grounded questions through a secured web UI — all without human intervention between runs.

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
┌─────────────────────────────────────────────────────────────────────────┐
│                           ResearchRadar                                 │
│                                                                         │
│   ┌─────────────────────────────────────────────────────────────────┐   │
│   │                    External Sources                             │   │
│   │   arXiv API (primary)        Semantic Scholar API (enrichment)  │   │
│   └───────────────────────────────┬─────────────────────────────────┘   │
│                                   │                                     │
│   ┌───────────────────────────────▼─────────────────────────────────┐   │
│   │                    Ingestion Pipeline                           │   │
│   │  arxiv_client → semantic_scholar_client → pdf_extractor         │   │
│   │  ↓ tenacity retry on all HTTP calls                             │   │
│   │  ↓ HEAD check before PDF download (size gate ≤15MB)            │   │
│   │  ↓ 30s timeout on all requests                                  │   │
│   └───────────────────────────────┬─────────────────────────────────┘   │
│                                   │                                     │
│   ┌───────────────────────────────▼─────────────────────────────────┐   │
│   │              Deduplication & Validation Engine                  │   │
│   │  1. Exact arXiv ID match (SQLite)                               │   │
│   │  2. Semantic similarity check (ChromaDB, threshold 0.97)        │   │
│   │  3. Source URL allowlist (arxiv.org / semanticscholar.org only) │   │
│   │  4. Archival age flag (papers >2 years → is_archival=True)      │   │
│   └───────────────────────────────┬─────────────────────────────────┘   │
│                                   │                                     │
│   ┌───────────────────────────────▼─────────────────────────────────┐   │
│   │                       Storage Layer                             │   │
│   │                                                                 │   │
│   │   SQLite/radar.db (WAL mode)       ChromaDB (server mode)       │   │
│   │   ┌────────────────────┐       ┌──────────────────────────┐    │   │
│   │   │ papers             │       │ paper_embeddings          │    │   │
│   │   │ run_logs           │       │ (cosine, all-MiniLM-L6)  │    │   │
│   │   └────────────────────┘       └──────────────────────────┘    │   │
│   └───────────────────────────────┬─────────────────────────────────┘   │
│                                   │                                     │
│   ┌───────────────────────────────▼─────────────────────────────────┐   │
│   │                       Agent Layer                               │   │
│   │   OpenAI API (127.0.0.1:11434, never public) → gemma4-e2b:q4        │   │
│   │   summarizer.py → summarize / explain / report                  │   │
│   │   repair_missing_summaries() → heals NULL summaries after crash  │   │
│   └───────────────────────────────┬─────────────────────────────────┘   │
│                                   │                                     │
│   ┌───────────────────────────────▼─────────────────────────────────┐   │
│   │              Process Layout (two separate processes)            │   │
│   │                                                                 │   │
│   │   Process A: main.py --daemon                                   │   │
│   │   └── APScheduler (max_instances=1 per job)                     │   │
│   │       ├── Daily 08:00 → IngestionPipeline                       │   │
│   │       └── Sunday 09:00 → check_for_updates()                    │   │
│   │                                                                 │   │
│   │   Process B: streamlit run interface/app.py                     │   │
│   │   └── Dashboard / Browse / Ask / Run Now (locked button)        │   │
│   └───────────────────────────────┬─────────────────────────────────┘   │
│                                   │                                     │
│   ┌───────────────────────────────▼─────────────────────────────────┐   │
│   │                  Web / Network Layer                            │   │
│   │   NGINX reverse proxy                                           │   │
│   │   ├── HTTPS (Let's Encrypt)                                     │   │
│   │   ├── Rate limiting: 10 req/min per IP                          │   │
│   │   ├── Auth: HTTP Basic (before Streamlit loads)                 │   │
│   │   └── Block :11434 from public internet                         │   │
│   └─────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────┘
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
| **SQL Storage** | SQLite (WAL mode) + SQLAlchemy ORM | Zero infrastructure for dev; WAL mode for concurrent reads |
| **Vector Storage** | [ChromaDB](https://www.trychroma.com/) (server mode) | Client-server mode prevents file-lock crashes across processes |
| **Embeddings** | `all-MiniLM-L6-v2` (local) | No API calls needed for dedup; ~80MB, runs entirely offline |
| **Retry Logic** | [tenacity](https://tenacity.readthedocs.io/) | Exponential backoff on all external HTTP calls |
| **Scheduler** | [APScheduler](https://apscheduler.readthedocs.io/) | In-process scheduling in a dedicated daemon process |
| **Interface** | [Streamlit](https://streamlit.io/) | Fast to build, Python-native, excellent for data apps |
| **Reverse Proxy** | NGINX | HTTPS termination, rate limiting, HTTP Basic Auth |
| **Logging** | Python `logging` + `RotatingFileHandler` | Persistent structured logs that survive process restarts |
| **Containers** | Docker + docker-compose | Reproducible deployment across machines |
| **Config** | YAML + python-dotenv | Clean separation of secrets and configuration |

---

## Project Structure

```
research-radar/
│
├── ingestion/                      # Data collection and validation
│   ├── __init__.py
│   ├── arxiv_client.py             # arXiv API wrapper (tenacity retry, namespace-aware XML)
│   ├── semantic_scholar_client.py  # Semantic Scholar wrapper (graceful fallback on failure)
│   ├── pdf_extractor.py            # PDF download with size gate, timeout, context-manager cleanup
│   ├── pipeline.py                 # Main ingestion orchestrator
│   ├── dedup.py                    # Deduplication & validation engine
│   └── scheduler.py                # APScheduler job definitions (max_instances=1)
│
├── storage/                        # Database layer
│   ├── __init__.py
│   ├── models.py                   # SQLAlchemy ORM table definitions
│   ├── manager.py                  # StorageManager: upsert, query, log, repair
│   └── radar.db                    # SQLite database — git-ignored
│
├── agent/                          # LLM-powered intelligence layer
│   ├── __init__.py
│   └── summarizer.py               # SummarizationAgent: summarize, explain, report, repair
│
├── interface/                      # Web interface
│   ├── __init__.py
│   └── app.py                      # Streamlit app (no APScheduler inside; session-namespaced state)
│
├── tests/                          # Unit and integration tests
│   ├── test_dedup.py               # 6 dedup cases including false-positive threshold test
│   ├── test_storage.py
│   ├── test_ingestion.py           # Mocked HTTP responses via responses library
│   └── test_summarizer.py          # Mocked OpenAI API responses
│
├── reports/                        # Auto-generated run reports — git-ignored
│   └── YYYY-MM-DD.md
│
├── logs/                           # Rotating log files — git-ignored
│   └── radar.log
│
├── chroma_store/                   # ChromaDB persistent storage — git-ignored
│
├── deploy/                         # Deployment configuration
│   ├── nginx.conf                  # NGINX reverse proxy with auth + rate limiting
│   ├── radar-app.service           # systemd unit for Streamlit process
│   ├── radar-daemon.service        # systemd unit for scheduler daemon process
│   └── Dockerfile                  # Container definition
│
├── docker-compose.yml              # Wires app + ChromaDB server + OpenAI API
├── config.yaml                     # Search queries and pipeline settings
├── .env                            # Secrets — NEVER commit this
├── .env.example                    # Safe template for .env
├── .gitignore                      # Excludes .env, radar.db, chroma_store/, logs/, reports/
├── requirements.txt
├── main.py                         # CLI entrypoint: --run-now | --check-updates | --daemon | --repair
└── README.md
```

---

## Build Roadmap

This project is being built in 6 sequential phases. Each phase produces a testable, working component before the next phase begins. Security and reliability fixes identified in the audit are integrated into the phase where they naturally belong — not deferred to the end.

---

### Phase 1 — Foundation & Storage Schema

**Goal:** Establish the database schema, logging system, and project skeleton that all subsequent phases depend on.

**Status:** `[ ] Not Started`

**Key tasks:**
- Set up Python virtual environment and install all dependencies including `tenacity`, `responses` (for test mocking)
- Create `.gitignore` immediately — before any other file: exclude `.env`, `radar.db`, `chroma_store/`, `logs/`, `reports/`
- Configure Python `logging` with `RotatingFileHandler` in a shared `utils/logger.py` — every module imports from here, never uses `print()`
- Define SQLite schema with `papers` and `run_logs` tables using SQLAlchemy ORM
- **Enable WAL mode on SQLite at connection time:**
  ```python
  engine = create_engine("sqlite:///radar.db")
  with engine.connect() as conn:
      conn.execute(text("PRAGMA journal_mode=WAL"))
  ```
- Start ChromaDB in **server mode**, not embedded mode:
  ```bash
  chroma run --path ./chroma_store --port 8001
  ```
  Connect via `chromadb.HttpClient(host="localhost", port=8001)` — this prevents file-lock crashes when the scheduler and Streamlit run as separate processes
- Pre-download the embedding model explicitly during setup so the first pipeline run does not silently hang:
  ```python
  from chromadb.utils import embedding_functions
  ef = embedding_functions.SentenceTransformerEmbeddingFunction("all-MiniLM-L6-v2")
  ef(["warmup"])  # forces download on setup, not on first paper
  ```
- Build `StorageManager` with `upsert_paper()`, `get_paper_by_arxiv_id()`, `paper_exists()`, `log_run()`, and `get_papers_missing_summaries()`
- Create `.env.example` with all required keys documented

**Done when:** Running `python storage/manager.py` inserts a mock paper into both SQLite and ChromaDB, retrieves it by arXiv ID, prints the title, and writes a line to `logs/radar.log` — all with zero errors.

**Estimated effort:** 5–7 hours

---

### Phase 2 — Ingestion Pipeline

**Goal:** Build the pipeline that searches trusted APIs, fetches paper metadata and PDF content, and writes clean records to storage — with robust error handling on every network call.

**Status:** `[ ] Not Started`

**Key tasks:**
- Build `ArxivClient` — query arXiv API and parse Atom XML with **explicit namespace handling**:
  ```python
  ns = {'atom': 'http://www.w3.org/2005/Atom',
        'arxiv': 'http://arxiv.org/schemas/atom'}
  title = entry.find('atom:title', ns).text
  ```
  Missing the namespace means every field returns `None` silently — this is the most common silent failure in arXiv clients
- Wrap **all** HTTP calls in `tenacity` retry decorator with exponential backoff:
  ```python
  from tenacity import retry, stop_after_attempt, wait_exponential
  @retry(stop=stop_after_attempt(3), wait=wait_exponential(min=4, max=30))
  def _fetch(self, url): ...
  ```
- Add 3-second sleep between paginated arXiv requests (ToS requirement); `tenacity` handles the retry sleep separately
- Build `SemanticScholarClient` — wrap **every call** in `try/except`; on any failure log a warning and return `None` so the pipeline continues with arXiv-only data. S2 is enrichment, not a dependency
- Build `PDFExtractor` with three safety layers:
  1. `HEAD` request first to check `Content-Length` — skip if > 15MB
  2. `requests.get(url, timeout=30)` — never omit the timeout
  3. `with tempfile.NamedTemporaryFile(suffix=".pdf", delete=True) as f:` — guaranteed cleanup even on exception
  ```python
  import tempfile, requests, fitz
  def extract(self, pdf_url: str) -> str:
      try:
          head = requests.head(pdf_url, timeout=10)
          size = int(head.headers.get("Content-Length", 0))
          if size > 15 * 1024 * 1024:
              return ""  # size gate
          with tempfile.NamedTemporaryFile(suffix=".pdf", delete=True) as f:
              resp = requests.get(pdf_url, timeout=30)
              f.write(resp.content)
              f.flush()
              doc = fitz.open(f.name)
              return "".join(p.get_text() for i, p in enumerate(doc) if i < 2)[:3000]
      except Exception as e:
          self.logger.warning(f"PDF extraction failed for {pdf_url}: {e}")
          return ""  # always return string, never raise
  ```
- Build `IngestionPipeline` class accepting a configurable query list and `since_date`

**Done when:** Running `python ingestion/pipeline.py --query "chain of thought prompting" --max 20` returns a table of papers stored in `radar.db`, with failures logged to `logs/radar.log` rather than crashing the process.

**Estimated effort:** 8–12 hours

---

### Phase 3 — Deduplication & Validation Engine

**Goal:** Enforce quality constraints — no duplicates, no untrusted sources, no stale re-ingestion — with correctly tuned thresholds.

**Status:** `[ ] Not Started`

**Key tasks:**
- Build `DeduplicationEngine` with three sequential checks:
  1. **Exact match** — check arXiv ID in SQLite; if found, route to update checker
  2. **Semantic match** — query ChromaDB top-3; use **0.97 threshold** (not 0.92 — see vulnerability #18):
     ```python
     # 0.97 is safe for title+abstract embeddings of research papers
     # 0.92 would falsely reject different papers on the same topic
     SEMANTIC_THRESHOLD = 0.97
     results = collection.query(query_texts=[title + " " + abstract], n_results=3)
     if any(d < (1 - SEMANTIC_THRESHOLD) for d in results["distances"][0]):
         return "duplicate"
     ```
  3. **Source validation** — allowlist check:
     ```python
     ALLOWED_DOMAINS = {"arxiv.org", "semanticscholar.org"}
     from urllib.parse import urlparse
     if urlparse(url).netloc not in ALLOWED_DOMAINS:
         return "rejected_source"
     ```
- Add `freshness_check()` — papers > 2 years old get `is_archival=True`, not silently dropped
- Add input sanitisation helper used by Phase 6's "Ask a Paper" text box:
  ```python
  def sanitise_question(raw: str) -> str:
      cleaned = raw.strip()[:500]           # hard length cap
      cleaned = re.sub(r'[<>{}\[\]\\]', '', cleaned)  # strip injection chars
      return cleaned
  ```
- Write unit tests covering: exact duplicate rejected, semantic near-duplicate correctly rejected at 0.97, two different papers on same topic correctly accepted, invalid source rejected, old paper flagged, input sanitisation strips injection attempt

**Done when:** Pipeline runs twice on same query → zero new inserts on second run. All 6 pytest cases pass.

**Estimated effort:** 6–8 hours

---

### Phase 4 — Summarization & Explanation Layer

**Goal:** Give every stored paper a structured LLM-generated summary and build grounded question-answering — with a repair mechanism for when OpenAI API crashes mid-batch.

**Status:** `[ ] Not Started`

**LLM:** `batiai/gemma4-e2b:q4` via OpenAI API at `http://127.0.0.1:11434` (loopback only — never a public IP)

**Key tasks:**
- Build `SummarizationAgent` using the `ollama` Python package:
  ```python
  import ollama, os
  client = ollama.Client(host=os.getenv("OLLAMA_HOST", "http://127.0.0.1:11434"))
  MODEL = os.getenv("OLLAMA_MODEL", "batiai/gemma4-e2b:q4")
  ```
- Write `_chat()` helper with explicit OpenAI API options:
  ```python
  options={"temperature": 0.2, "num_predict": 1024, "num_ctx": 4096}
  ```
- Write `summarize_paper()` producing 4-section structured summary
- Write `explain_paper()` — answers using only stored content; explicitly states when information is absent; applies `sanitise_question()` on every user input before it enters the prompt
- Write `generate_run_report()` — Markdown report with dominant research theme
- Write `repair_missing_summaries()` — queries `WHERE summary IS NULL` and re-runs summarization; call via `main.py --repair`. This handles the case where OpenAI API crashed mid-batch and left papers without summaries that the dedup engine now treats as fully ingested
- Only summarize papers where `summary IS NULL` during normal runs

**Done when:** Every paper in `radar.db` has a non-null `summary`. Running `python main.py --repair` on a DB with manually nulled summaries restores them. `explain_paper()` called with a prompt-injection attempt in the question returns a normal answer, not a broken response.

**Estimated effort:** 6–10 hours

---

### Phase 5 — Update Detection & Refresh Mechanism

**Goal:** Detect when stored papers release new arXiv versions, refresh content and summaries, and surface papers gaining citation traction.

**Status:** `[ ] Not Started`

**Key tasks:**
- Build `check_for_updates()` — batch-query arXiv using `id_list` parameter; compare returned version number against stored `version` field
- On version bump: re-extract PDF → re-summarize with diff-aware prompt → update SQLite fields → delete old ChromaDB embedding by ID → re-insert new embedding
- Build `semantic_scholar_citation_refresh()` — re-query S2 for papers older than 30 days; update citation count field
- All `check_for_updates()` HTTP calls go through the same `tenacity` retry decorator from Phase 2
- Log all updates to `run_logs` with `status="update"`
- Register `SIGTERM` and `SIGINT` signal handlers so a kill signal during an update run waits for the current paper to finish before exiting:
  ```python
  import signal, sys
  shutdown_requested = False
  def _handle_signal(sig, frame):
      global shutdown_requested
      shutdown_requested = True
  signal.signal(signal.SIGTERM, _handle_signal)
  signal.signal(signal.SIGINT, _handle_signal)
  # Check shutdown_requested between each paper in the batch loop
  ```

**Done when:** Insert a known arXiv paper at v1. Run `check_for_updates()`. DB shows version=2, updated summary, and a `run_logs` entry. Sending SIGTERM during the run waits for the current paper and exits cleanly without DB corruption.

**Estimated effort:** 6–8 hours

---

### Phase 6 — Scheduling, Interface & Web Deployment

**Goal:** Automate the pipeline on a schedule, build the secured web interface, and deploy both as stable background services.

**Status:** `[ ] Not Started`

**Key tasks — Scheduler (separate process, not inside Streamlit):**
- Build `Scheduler` in `ingestion/scheduler.py` with `max_instances=1` on every job:
  ```python
  scheduler.add_job(run_ingest, 'cron', hour=8,   max_instances=1)
  scheduler.add_job(run_update, 'cron', day_of_week='sun', hour=9, max_instances=1)
  ```
- Start via `main.py --daemon`; this is Process A. Streamlit is Process B. They never share a Python process

**Key tasks — Streamlit interface:**
- Build four views: Dashboard, Browse Papers, Ask a Paper, Run Now
- Namespace all session state by session ID to prevent bleed between users:
  ```python
  import uuid
  if "session_id" not in st.session_state:
      st.session_state.session_id = str(uuid.uuid4())
  run_key = f"{st.session_state.session_id}_running"
  ```
- Lock the "Run Now" button while a run is in progress:
  ```python
  if st.session_state.get(run_key, False):
      st.button("Pipeline Running...", disabled=True)
  else:
      if st.button("Run Now"):
          st.session_state[run_key] = True
          # trigger pipeline
  ```
- Use `st.spinner()` on all long operations; `st.progress()` for batch summarization
- Stream OpenAI API responses in "Ask a Paper" view using `client.chat(..., stream=True)`
- Run Streamlit in production mode: `streamlit run interface/app.py --server.fileWatcherType none`

**Key tasks — NGINX and HTTPS:**
- Install NGINX and certbot; obtain Let's Encrypt certificate
- `deploy/nginx.conf` must include:
  ```nginx
  # Rate limiting
  limit_req_zone $binary_remote_addr zone=radar:10m rate=10r/m;
  limit_req zone=radar burst=20 nodelay;

  # HTTP Basic Auth (blocks access before Streamlit loads)
  auth_basic "ResearchRadar";
  auth_basic_user_file /etc/nginx/.htpasswd;

  # Proxy to Streamlit
  location / {
      proxy_pass http://127.0.0.1:8501;
      proxy_http_version 1.1;
      proxy_set_header Upgrade $http_upgrade;
      proxy_set_header Connection "upgrade";
  }
  ```
- OpenAI API must bind to loopback only. In OpenAI API's systemd service, set:
  ```
  Environment="OLLAMA_HOST=127.0.0.1:11434"
  ```

**Key tasks — systemd services:**
- `deploy/radar-app.service` — starts Streamlit, restarts on crash
- `deploy/radar-daemon.service` — starts `main.py --daemon`, restarts on crash
- Both services run as a non-root user

**Done when:** `https://your-domain.com` opens the UI behind a login prompt. The pipeline runs automatically at 8am. Both services survive a server reboot. Killing either process does not corrupt the database.

**Estimated effort:** 10–14 hours

---

## Setup & Installation

### Prerequisites

- Python 3.11+
- [OpenAI API](https://ollama.com/download) installed and running
- The model pulled locally:
  ```bash
  ollama pull batiai/gemma4-e2b:q4
  ```
- A free [Semantic Scholar API key](https://www.semanticscholar.org/product/api)
- NGINX (for web deployment only)

### Install

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/research-radar.git
cd research-radar

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Verify OpenAI API is working

```bash
python3 -c "
import ollama
client = ollama.Client(host='http://127.0.0.1:11434')
r = client.chat(
    model='batiai/gemma4-e2b:q4',
    messages=[{'role': 'user', 'content': 'Say hello in one sentence.'}]
)
print(r['message']['content'])
"
```

### Start ChromaDB server (required before any other component)

```bash
# ChromaDB must run as a server so the scheduler and Streamlit can share it
# without file-lock conflicts
chroma run --path ./chroma_store --port 8001
```

---

## Configuration

Copy `.env.example` to `.env` and fill in your values:

```bash
cp .env.example .env
```

`.env.example`:
```bash
# Semantic Scholar — register free at semanticscholar.org/product/api
SEMANTIC_SCHOLAR_API_KEY=your_key_here

# OpenAI API — MUST be 127.0.0.1, never 0.0.0.0, to keep it off the public internet
OLLAMA_HOST=http://127.0.0.1:11434
OLLAMA_MODEL=batiai/gemma4-e2b:q4

# ChromaDB server
CHROMA_HOST=localhost
CHROMA_PORT=8001
```

Edit `config.yaml` to set your search topics and pipeline settings:

```yaml
queries:
  - "large language models"
  - "AI agents autonomous"
  - "diffusion models image generation"
  - "reinforcement learning from human feedback"
  - "multimodal models vision language"

pipeline:
  max_results_per_query: 30
  since_days: 7
  pdf_max_pages: 2
  pdf_max_chars: 3000
  pdf_max_size_mb: 15          # HEAD check before download
  http_timeout_seconds: 30     # applied to every requests.get() call
  http_retry_attempts: 3       # tenacity max attempts

deduplication:
  semantic_similarity_threshold: 0.97   # 0.97 not 0.92 — see Known Vulnerabilities
  archival_age_years: 2

schedule:
  ingest_cron: "0 8 * * *"     # Daily at 8am
  update_cron: "0 9 * * 0"     # Weekly Sunday at 9am
```

---

## Usage

### Start ChromaDB server first
```bash
chroma run --path ./chroma_store --port 8001
```

### Run the web interface
```bash
streamlit run interface/app.py --server.fileWatcherType none
```

### Start the scheduler daemon (separate terminal or systemd)
```bash
python main.py --daemon
```

### Run a manual ingestion
```bash
python main.py --run-now
# Report saved to reports/YYYY-MM-DD.md
```

### Repair papers with missing summaries
```bash
python main.py --repair
# Re-summarizes any paper where summary IS NULL
```

### Check for paper version updates
```bash
python main.py --check-updates
```

### Run tests
```bash
pytest tests/ -v
```

---

## Deployment Guide

### Local development
Run three terminals: ChromaDB server, Streamlit, scheduler daemon. No NGINX needed.

### Server / VPS deployment

**1. Set up OpenAI API to bind loopback only**
```bash
# Edit OpenAI API's systemd service
sudo systemctl edit ollama
# Add:
[Service]
Environment="OLLAMA_HOST=127.0.0.1:11434"
sudo systemctl restart ollama
```

**2. Install NGINX and get SSL certificate**
```bash
sudo apt install nginx certbot python3-certbot-nginx
sudo certbot --nginx -d your-domain.com
```

**3. Configure NGINX**

Copy `deploy/nginx.conf` to `/etc/nginx/sites-available/researchradar` and enable it. The config includes HTTP Basic Auth, rate limiting, and WebSocket upgrade headers (required by Streamlit).

**4. Create the .htpasswd file for Basic Auth**
```bash
sudo htpasswd -c /etc/nginx/.htpasswd your_username
```

**5. Install systemd services**
```bash
sudo cp deploy/radar-app.service /etc/systemd/system/
sudo cp deploy/radar-daemon.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable radar-app radar-daemon
sudo systemctl start radar-app radar-daemon
```

### Docker deployment
```bash
docker-compose up -d
```
The `docker-compose.yml` wires three containers: the main app (Streamlit + scheduler), ChromaDB server, and OpenAI API. OpenAI API is not exposed on any public port.

---

## Known Vulnerabilities & Mitigations

This section documents every identified risk and the mitigation built into the project. It is updated as new issues are found.

---

### 🔴 Critical — Security

| # | Vulnerability | Impact | Mitigation |
|---|---|---|---|
| 1 | No authentication on web interface | Anyone can view papers, trigger pipeline runs, spam the DB | NGINX HTTP Basic Auth blocks access before Streamlit loads |
| 2 | `.env` file accidentally committed | Semantic Scholar API key exposed publicly | `.gitignore` excludes `.env` from day 1; `.env.example` is the only committed template |
| 3 | OpenAI API API publicly accessible | Anyone on the internet can call your local LLM | `OLLAMA_HOST=127.0.0.1:11434` in OpenAI API's systemd env; NGINX blocks port 11434 |
| 4 | No HTTPS | All traffic including auth credentials sent in plaintext | NGINX + Let's Encrypt SSL certificate |
| 5 | Prompt injection via "Ask a Paper" input | Malicious user input overrides LLM system prompt | `sanitise_question()` strips special chars, enforces 500-char cap before prompt assembly |

---

### 🟠 High — Architectural

| # | Vulnerability | Impact | Mitigation |
|---|---|---|---|
| 6 | SQLite write-lock under concurrent users | Deadlock when multiple users hit the UI while pipeline runs | WAL mode enabled at connection time via `PRAGMA journal_mode=WAL` |
| 7 | APScheduler initialised inside Streamlit | Streamlit reruns on every interaction → duplicate jobs, runaway processes | Scheduler runs in `main.py --daemon` as a completely separate process |
| 8 | Streamlit session state bleed between users | One user's query results appear in another user's view | All `st.session_state` keys namespaced by `uuid4()` session ID |
| 9 | ChromaDB file-lock crash | Scheduler and Streamlit both open `chroma_store/` → one crashes | ChromaDB runs as server (`chroma run`); both processes connect as HTTP clients |
| 10 | No process manager | App dies when terminal closes | systemd service files with `Restart=always` |

---

### 🟡 Medium — Pipeline Reliability

| # | Vulnerability | Impact | Mitigation |
|---|---|---|---|
| 11 | PDF download hangs indefinitely | Scheduler job blocks forever on slow arXiv response | `requests.get(url, timeout=30)` on every HTTP call, no exceptions |
| 12 | No PDF size check before download | 50MB+ PDFs cause OOM crashes on low-RAM machines | `HEAD` request checks `Content-Length`; skip if > 15MB |
| 13 | No exponential backoff on API failures | 503 from arXiv crashes the pipeline run | `tenacity` decorator with `wait_exponential(min=4, max=30)` on all HTTP calls |
| 14 | S2 API failure crashes pipeline | Entire run fails if Semantic Scholar is down | Every S2 call in `try/except`; pipeline continues with arXiv-only data |
| 15 | PDF temp file not cleaned up on exception | Disk fills up over many runs | `with tempfile.NamedTemporaryFile(delete=True)` guarantees cleanup |
| 16 | arXiv XML namespace not handled | Every metadata field returns `None` silently | Explicit `ns = {'atom': 'http://www.w3.org/2005/Atom'}` dict used in all `find()` calls |
| 17 | Embedding model downloads silently on first use | App appears frozen for 2–5 minutes with no output | Model pre-downloaded in setup step with explicit log message |
| 18 | Dedup threshold 0.92 too aggressive | Different papers on same topic incorrectly rejected | Threshold set to 0.97; documented in `config.yaml` with explanation |
| 19 | Scheduler jobs overlap if they run long | Two concurrent runs corrupt the DB | `max_instances=1` on every `scheduler.add_job()` call |
| 20 | Papers stored without summary after OpenAI API crash | Papers permanently stuck with `summary=NULL`; dedup engine treats them as complete | `repair_missing_summaries()` in `main.py --repair` re-runs summarization on all NULLs |

---

### 🔵 Low — Web Interface

| # | Vulnerability | Impact | Mitigation |
|---|---|---|---|
| 21 | "Run Now" button has no lock | Double-click triggers two concurrent pipeline runs | Button disabled via `st.session_state` while a run is in progress |
| 22 | No rate limiting on web interface | Bots can hammer semantic search, exhaust ChromaDB | NGINX rate limit: 10 req/min per IP |
| 23 | No loading state on long operations | Blank screen during summarization looks like a crash | `st.spinner()` on pipeline runs; `st.progress()` on batch summarization |
| 24 | Streamlit file watcher kills in-flight jobs | Dev mode reloads process on file change, aborting runs | Production launch uses `--server.fileWatcherType none` |

---

### ⚪ Deployment

| # | Vulnerability | Impact | Mitigation |
|---|---|---|---|
| 25 | No containerisation | Works on dev machine, breaks on server due to OS/path differences | `Dockerfile` + `docker-compose.yml` in `deploy/` |
| 26 | No health check | No way to detect silent failure without opening the UI | `/healthz` endpoint checks DB connectivity + OpenAI API availability; monitored by systemd |
| 27 | No structured logging | `print()` output disappears in production | `logging` + `RotatingFileHandler` in `utils/logger.py` from Phase 1 |
| 28 | No graceful shutdown | SIGTERM mid-pipeline corrupts SQLite WAL or ChromaDB index | `SIGTERM`/`SIGINT` handlers set a flag; current paper finishes before exit |

---

## Constraints & Design Principles

These constraints are enforced in code, not just convention:

1. **Trusted sources only** — The pipeline rejects any paper whose URL does not originate from `arxiv.org` or `semanticscholar.org`. Enforced via allowlist in `dedup.py`.

2. **No duplicates** — Every incoming paper passes through a two-stage dedup check (exact arXiv ID + semantic vector similarity at 0.97 threshold) before it can be written to the database.

3. **No stale re-ingestion** — Papers already in the database are routed to the update checker, not re-inserted. The `since_date` parameter ensures the pipeline only fetches papers newer than the last run.

4. **Grounded answers only** — `explain_paper()` uses only content stored in the database. The LLM prompt explicitly instructs the model to state when information is absent rather than hallucinate.

5. **Local-first** — The LLM runs entirely on your machine via OpenAI API. No paper content or user questions are sent to external AI APIs.

6. **Fail loudly, recover gracefully** — Every failure is logged with full traceback. Pipeline failures never leave the database in an inconsistent state. The `--repair` flag recovers from any partially completed run.

---

## Current Progress

| Phase | Description | Status |
|---|---|---|
| Phase 1 | Foundation & Storage Schema | `[ ] Not Started` |
| Phase 2 | Ingestion Pipeline | `[ ] Not Started` |
| Phase 3 | Deduplication & Validation | `[ ] Not Started` |
| Phase 4 | Summarization & Explanation | `[ ] Not Started` |
| Phase 5 | Update Detection | `[ ] Not Started` |
| Phase 6 | Scheduling & Web Interface | `[ ] Not Started` |

> This table is updated as phases are completed.

---

## Roadmap & Future Work

The following are planned improvements after the core 6 phases are complete:

- [ ] **Postgres migration** — Move from SQLite to Postgres for true multi-user concurrent write support; prioritise before any public multi-user deployment
- [ ] **Multi-source expansion** — Add support for NeurIPS, ICML, ICLR proceedings APIs
- [ ] **Citation graph** — Visualize which stored papers cite each other
- [ ] **Alert system** — Email or desktop notification when a paper on a tracked topic is published
- [ ] **Export** — Export filtered paper sets to BibTeX or CSV for use in academic writing
- [ ] **Better embeddings** — Swap `all-MiniLM-L6-v2` for a domain-specific scientific embeddings model (e.g., `allenai/specter2`)
- [ ] **Fine-tuning data** — Use stored summaries as training data for a domain-adapted model
- [ ] **OAuth / multi-user auth** — Replace HTTP Basic Auth with proper OAuth2 if the tool is shared with others

---

## Author

Built by a 3rd-year AI/ML research student as both a practical tool and a learning project in autonomous agent design, data pipeline engineering, and local LLM deployment.

- All LLM inference runs locally via OpenAI API — no paid APIs required
- Built iteratively, one testable phase at a time with security baked in from Phase 1
- Designed to be a long-running personal research assistant

---

*ResearchRadar is a personal project and is not affiliated with arXiv, Semantic Scholar, or any academic institution.*
