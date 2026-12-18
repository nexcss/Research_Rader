# Graph Report - research-radar  (2026-12-12)

## Corpus Check
- 70 files · ~25,285 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 4 file(s) not represented in the graph (top: (none) 2, .example 1, .ico 1)

## Summary
- 553 nodes · 1098 edges · 38 communities (21 shown, 17 thin omitted)
- Extraction: 86% EXTRACTED · 14% INFERRED · 0% AMBIGUOUS · INFERRED: 157 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `95ab1365`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- StorageManager
- manager.py
- pipeline.py
- server.py
- App.tsx
- ResearchRadar 🔭
- playwright_sync_api
- start.py
- compilerOptions
- dependencies
- pipeline
- chroma
- package.json
- manifest.json
- Available Scripts
- repos
- reportWebVitals.ts
- scripts
- Secret Management
- 001_add_event_logging.py
- extends
- browserslist
- @testing-library/jest-dom
- autoprefixer@^10.5.2
- react-scripts@5.0.1
- tailwindcss@^3.4.19
- @types/jest@^27.5.2
- @types/node@^16.18.126
- @types/react@^19.2.17
- start.sh script

## God Nodes (most connected - your core abstractions)
1. `StorageManager` - 63 edges
2. `SummarizationAgent` - 29 edges
3. `LogManager` - 22 edges
4. `get_logger()` - 19 edges
5. `IngestionPipeline` - 18 edges
6. `ResearchRadar 🔭` - 17 edges
7. `compilerOptions` - 16 edges
8. `UpdateChecker` - 16 edges
9. `Event` - 16 edges
10. `run_now()` - 15 edges

## Surprising Connections (you probably didn't know these)
- `Known Vulnerabilities & Mitigations` --references--> `sanitise_question()`  [INFERRED]
  README.md → ingestion/dedup.py
- `1. Data Ingestion & Enrichment Pipeline` --references--> `ArxivClient`  [INFERRED]
  README.md → ingestion/arxiv_client.py
- `1. Data Ingestion & Enrichment Pipeline` --references--> `OpenAlexClient`  [INFERRED]
  README.md → ingestion/openalex_client.py
- `1. Data Ingestion & Enrichment Pipeline` --references--> `PDFExtractor`  [INFERRED]
  README.md → ingestion/pdf_extractor.py
- `1. Data Ingestion & Enrichment Pipeline` --references--> `SemanticScholarClient`  [INFERRED]
  README.md → ingestion/semantic_scholar_client.py

## Import Cycles
- None detected.

## Communities (38 total, 17 thin omitted)

### Community 0 - "StorageManager"
Cohesion: 0.06
Nodes (25): SummarizationAgent, repair_pipeline(), _run_repair_bg(), run_pipeline(), _run_pipeline_bg(), IngestionPipeline, ResearchRadarScheduler, UpdateChecker (+17 more)

### Community 1 - "manager.py"
Cohesion: 0.05
Nodes (15): 3. Storage & Three-Tier Audit Logging Layer, Key Features, LogManager, AuditLog, Base, Event, MetricsDaily, Paper (+7 more)

### Community 2 - "pipeline.py"
Cohesion: 0.06
Nodes (17): ArxivClient, DeduplicationEngine, sanitise_question(), OpenAlexClient, PDFExtractor, SemanticScholarClient, 1. Data Ingestion & Enrichment Pipeline, base_paper() (+9 more)

### Community 3 - "server.py"
Cohesion: 0.07
Nodes (26): add_query(), ArxivIngestRequest, ArxivSearchRequest, ask_paper(), AskRequest, delete_query(), extraction_worker(), get_paper_detail() (+18 more)

### Community 4 - "App.tsx"
Cohesion: 0.07
Nodes (33): App(), Layout(), root, AskPaper(), fetchStoredPapers(), handleIngestAndSelect(), handleSelectPaper(), Message (+25 more)

### Community 5 - "ResearchRadar 🔭"
Cohesion: 0.06
Nodes (32): 2. Deduplication & Source Validation, 4. AI Summarization & Multi-Turn Tutor Agent, 5. FastAPI REST API Layer, 6. Modern React + TypeScript Web Interface, 7. Automated Background Scheduler & Update Daemon, 8. Unified System Launcher, An Autonomous AI Research Agent & Multi-Turn Tutor for Tracking AI/ML Advancements, Architecture Overview (+24 more)

### Community 6 - "playwright_sync_api"
Cohesion: 0.09
Nodes (5): browser_page(), navigate_to(), test_ask_a_paper(), test_run_pipeline_integration(), test_run_now()

### Community 7 - "start.py"
Cohesion: 0.19
Nodes (10): ensure_venv(), free_port(), is_port_in_use(), main(), parse_args(), resolve_python_path(), test_is_port_in_use(), test_parse_args_defaults() (+2 more)

### Community 8 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, allowJs, allowSyntheticDefaultImports, esModuleInterop, forceConsistentCasingInFileNames, isolatedModules, jsx, lib (+9 more)

### Community 9 - "dependencies"
Cohesion: 0.18
Nodes (11): dependencies, react@^19.2.7, react-router-dom@^7.18.1, @testing-library/react@^16.3.2, @testing-library/user-event@^13.5.0, @types/react-dom@^19.2.3, typescript@^4.9.5, @testing-library/react (+3 more)

### Community 10 - "pipeline"
Cohesion: 0.20
Nodes (9): deduplication, archival_age_years, semantic_similarity_threshold, pipeline, max_results_per_query, pdf_max_chars, pdf_max_pages, since_days (+1 more)

### Community 11 - "chroma"
Cohesion: 0.20
Nodes (9): image, ports, restart, volumes, services, chroma, version, volumes (+1 more)

### Community 12 - "package.json"
Cohesion: 0.20
Nodes (9): postcss@^8.5.16, react-dom@^19.2.7, @testing-library/dom@^10.4.1, name, private, version, postcss, react-dom (+1 more)

### Community 14 - "manifest.json"
Cohesion: 0.25
Nodes (7): background_color, display, icons, name, short_name, start_url, theme_color

### Community 15 - "Available Scripts"
Cohesion: 0.25
Nodes (7): Available Scripts, Getting Started with Create React App, Learn More, `npm run build`, `npm run eject`, `npm start`, `npm test`

### Community 16 - "repos"
Cohesion: 0.33
Nodes (5): id, repos, hooks, repo, rev

### Community 17 - "reportWebVitals.ts"
Cohesion: 0.50
Nodes (3): web-vitals@^2.1.4, reportWebVitals(), web-vitals

### Community 18 - "scripts"
Cohesion: 0.40
Nodes (5): scripts, build, eject, start, test

### Community 19 - "Secret Management"
Cohesion: 0.40
Nodes (4): Required Pre-commit Hook, Secret Management, Security Policy, Setting up your environment

### Community 21 - "extends"
Cohesion: 0.50
Nodes (4): eslintConfig, extends, react-app, react-app/jest

### Community 22 - "browserslist"
Cohesion: 0.67
Nodes (3): browserslist, development, production

## Knowledge Gaps
- **2 isolated node(s):** `react-app`, `react-app/jest`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 213 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `StorageManager` connect `StorageManager` to `manager.py`, `pipeline.py`, `server.py`?**
  _High betweenness centrality (0.120) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `StorageManager` (e.g. with `SummarizationAgent` and `IngestionPipeline`) actually correct?**
  _`StorageManager` has 9 INFERRED edges - model-reasoned connections that need verification._
- **What connects `react-app`, `react-app/jest` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `StorageManager` be split into smaller, more focused modules?**
  _Cohesion score 0.05966724039013196 - nodes in this community are weakly interconnected._
- **Why does `ResearchRadar 🔭` connect `ResearchRadar 🔭` to `StorageManager`, `manager.py`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `SummarizationAgent` (e.g. with `StorageManager` and `ResearchRadarScheduler`) actually correct?**
  _`SummarizationAgent` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `manager.py` be split into smaller, more focused modules?**
  _Cohesion score 0.052614052614052616 - nodes in this community are weakly interconnected._