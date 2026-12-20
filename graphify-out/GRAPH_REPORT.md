# Graph Report - research-radar  (2026-12-20)

## Corpus Check
- 70 files · ~22,533 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 4 file(s) not represented in the graph (top: (none) 2, .example 1, .ico 1)

## Summary
- 526 nodes · 1011 edges · 30 communities (21 shown, 9 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 118 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3d48dc96`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- SummarizationAgent
- manager.py
- pipeline.py
- .get_paper_by_arxiv_id
- App.tsx
- ResearchRadar 🔭
- playwright_sync_api
- start.py
- compilerOptions
- package.json
- pipeline
- chroma
- server.py
- test_api.py
- manifest.json
- Available Scripts
- repos
- StorageManager
- .upsert_paper
- Secret Management
- pytest
- test_storage_manager.py
- start.sh script

## God Nodes (most connected - your core abstractions)
1. `StorageManager` - 57 edges
2. `SummarizationAgent` - 24 edges
3. `get_logger()` - 19 edges
4. `LogManager` - 18 edges
5. `ResearchRadar 🔭` - 17 edges
6. `Event` - 16 edges
7. `compilerOptions` - 16 edges
8. `run_now()` - 15 edges
9. `ArxivClient` - 12 edges
10. `EventBus` - 11 edges

## Surprising Connections (you probably didn't know these)
- `Known Vulnerabilities & Mitigations` --references--> `sanitise_question()`  [INFERRED]
  README.md → ingestion/dedup.py
- `3. Storage & Three-Tier Audit Logging Layer` --references--> `AuditLog`  [INFERRED]
  README.md → storage/models.py
- `Key Features` --references--> `AuditLog`  [INFERRED]
  README.md → storage/models.py
- `3. Storage & Three-Tier Audit Logging Layer` --references--> `Event`  [INFERRED]
  README.md → storage/models.py
- `Key Features` --references--> `Event`  [INFERRED]
  README.md → storage/models.py

## Import Cycles
- None detected.

## Communities (30 total, 9 thin omitted)

### Community 0 - "SummarizationAgent"
Cohesion: 0.08
Nodes (16): SummarizationAgent, IngestionPipeline, main(), run_now(), migrate(), migrate(), main(), fake_paper() (+8 more)

### Community 1 - "manager.py"
Cohesion: 0.06
Nodes (13): 3. Storage & Three-Tier Audit Logging Layer, Key Features, LogManager, AuditLog, Base, Event, Paper, RunLog (+5 more)

### Community 2 - "pipeline.py"
Cohesion: 0.07
Nodes (18): search_arxiv_external(), ArxivClient, DeduplicationEngine, sanitise_question(), OpenAlexClient, PDFExtractor, SemanticScholarClient, 1. Data Ingestion & Enrichment Pipeline (+10 more)

### Community 3 - ".get_paper_by_arxiv_id"
Cohesion: 0.22
Nodes (9): ask_paper(), get_paper_detail(), get_paper_intro(), get_papers(), get_pipeline_history(), get_pipeline_progress(), ingest_arxiv_paper(), search_papers() (+1 more)

### Community 4 - "App.tsx"
Cohesion: 0.08
Nodes (28): App(), Layout(), API_BASE, root, AskPaper(), Message, DailyIngestion, Dashboard() (+20 more)

### Community 5 - "ResearchRadar 🔭"
Cohesion: 0.06
Nodes (32): 2. Deduplication & Source Validation, 4. AI Summarization & Multi-Turn Tutor Agent, 5. FastAPI REST API Layer, 6. Modern React + TypeScript Web Interface, 7. Automated Background Scheduler & Update Daemon, 8. Unified System Launcher, An Autonomous AI Research Agent & Multi-Turn Tutor for Tracking AI/ML Advancements, Architecture Overview (+24 more)

### Community 6 - "playwright_sync_api"
Cohesion: 0.09
Nodes (5): browser_page(), navigate_to(), test_ask_a_paper(), test_run_pipeline_integration(), test_run_now()

### Community 7 - "start.py"
Cohesion: 0.22
Nodes (10): ensure_venv(), free_port(), is_port_in_use(), main(), parse_args(), resolve_python_path(), test_is_port_in_use(), test_parse_args_defaults() (+2 more)

### Community 8 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, allowJs, allowSyntheticDefaultImports, esModuleInterop, forceConsistentCasingInFileNames, isolatedModules, jsx, lib (+9 more)

### Community 9 - "package.json"
Cohesion: 0.05
Nodes (47): browserslist, development, production, dependencies, autoprefixer@^10.5.2, postcss@^8.5.16, react@^19.2.7, react-dom@^19.2.7 (+39 more)

### Community 10 - "pipeline"
Cohesion: 0.18
Nodes (10): deduplication, archival_age_years, semantic_similarity_threshold, pipeline, max_results_per_query, pdf_max_chars, pdf_max_pages, since_days (+2 more)

### Community 11 - "chroma"
Cohesion: 0.20
Nodes (9): image, ports, restart, volumes, services, chroma, version, volumes (+1 more)

### Community 12 - "server.py"
Cohesion: 0.17
Nodes (7): ArxivIngestRequest, ArxivSearchRequest, AskRequest, load_config(), PipelineRunRequest, run_pipeline(), upload_paper()

### Community 14 - "manifest.json"
Cohesion: 0.25
Nodes (7): background_color, display, icons, name, short_name, start_url, theme_color

### Community 15 - "Available Scripts"
Cohesion: 0.25
Nodes (7): Available Scripts, Getting Started with Create React App, Learn More, `npm run build`, `npm run eject`, `npm start`, `npm test`

### Community 16 - "repos"
Cohesion: 0.33
Nodes (5): id, repos, hooks, repo, rev

### Community 17 - "StorageManager"
Cohesion: 0.16
Nodes (3): get_stats(), StorageManager, storage()

### Community 18 - ".upsert_paper"
Cohesion: 0.23
Nodes (4): UpdateChecker, check_updates(), test_citation_refresh_preservation_on_openalex_failure(), test_updater_summarize_paper_four_arguments()

### Community 19 - "Secret Management"
Cohesion: 0.40
Nodes (4): Required Pre-commit Hook, Secret Management, Security Policy, Setting up your environment

### Community 20 - "pytest"
Cohesion: 0.21
Nodes (6): _run_pipeline_bg(), run_repair(), _run_repair_bg(), Known Vulnerabilities & Mitigations, test_cleanup_orphaned_runs(), test_create_and_update_run_log()

### Community 21 - "test_storage_manager.py"
Cohesion: 0.29
Nodes (3): storage(), test_status_hold_workflow(), test_successful_summary_preserves_pdf_text()

## Knowledge Gaps
- **2 isolated node(s):** `react-app`, `react-app/jest`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 204 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **9 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `StorageManager` connect `StorageManager` to `SummarizationAgent`, `manager.py`, `pipeline.py`, `.get_paper_by_arxiv_id`, `server.py`, `.upsert_paper`, `pytest`, `test_storage_manager.py`?**
  _High betweenness centrality (0.110) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `StorageManager` (e.g. with `SummarizationAgent` and `IngestionPipeline`) actually correct?**
  _`StorageManager` has 7 INFERRED edges - model-reasoned connections that need verification._
- **What connects `react-app`, `react-app/jest` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `SummarizationAgent` be split into smaller, more focused modules?**
  _Cohesion score 0.0782312925170068 - nodes in this community are weakly interconnected._
- **Why does `ResearchRadar 🔭` connect `ResearchRadar 🔭` to `manager.py`, `pytest`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `LogManager` (e.g. with `AuditLog` and `Event`) actually correct?**
  _`LogManager` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `manager.py` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._