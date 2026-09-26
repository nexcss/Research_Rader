from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from storage.manager import StorageManager
from utils.env_check import validate_env

_env_warnings = validate_env()

app = FastAPI(title="ResearchRadar API")

# Log any env warnings at startup
for w in _env_warnings:
    print(w)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

storage = StorageManager()

@app.get("/api/stats")
def get_stats():
    all_papers = storage.get_all_arxiv_ids()
    total_papers = len(all_papers)
    needing_summary = storage.get_papers_needing_summary()
    summarized = total_papers - len(needing_summary)
    
    this_week = storage.get_papers_this_week()
    monthly_tokens = storage.get_monthly_token_usage()
    daily_ingestion = storage.get_daily_ingestion(days=14)
    
    return {
        "total_papers": total_papers,
        "summarized": summarized,
        "this_week": this_week,
        "system_status": "Nominal",
        "monthly_tokens": monthly_tokens,
        "daily_ingestion": daily_ingestion,
        "categories": []
    }


from pydantic import BaseModel
import datetime

from fastapi import FastAPI, File, Form, UploadFile

class AskRequest(BaseModel):
    arxiv_id: str = ""
    question: str = ""
    query: str = ""
    history: list[dict] = []

def serialize_paper(paper) -> dict:
    if isinstance(paper, dict):
        published_date = paper.get("published_date")
        created_at = paper.get("created_at")
        arxiv_id = paper.get("arxiv_id")
        title = paper.get("title")
        authors = paper.get("authors") or "Unknown"
        categories = paper.get("categories") or "cs.AI"
        abstract = paper.get("abstract") or ""
        pdf_text = paper.get("pdf_text") or ""
        summary = paper.get("summary") or ""
    else:
        published_date = paper.published_date
        created_at = paper.created_at
        arxiv_id = paper.arxiv_id
        title = paper.title
        authors = paper.authors or "Unknown"
        categories = paper.categories or "cs.AI"
        abstract = paper.abstract or ""
        pdf_text = getattr(paper, "pdf_text", "") or ""
        summary = getattr(paper, "summary", "") or ""

    year = published_date.year if published_date else (created_at.year if created_at else 2024)
    published_str = published_date.strftime("%Y-%m-%d") if published_date else (created_at.strftime("%Y-%m-%d") if created_at else "Unknown")
    
    source_url = paper.get("source_url") if isinstance(paper, dict) else getattr(paper, "source_url", "")
    pdf_url = paper.get("pdf_url") if isinstance(paper, dict) else getattr(paper, "pdf_url", "")
    if not source_url and arxiv_id:
        source_url = f"https://arxiv.org/abs/{arxiv_id}"

    return {
        "arxiv_id": arxiv_id,
        "title": title,
        "author": authors,
        "authors": authors,
        "year": year,
        "tag": categories,
        "categories": categories,
        "published": published_str,
        "abstract": abstract,
        "pdf_text": pdf_text,
        "summary": summary,
        "source_url": source_url,
        "pdf_url": pdf_url
    }


@app.get("/api/papers")
def get_papers():
    papers = storage.get_all_papers()
    needing_summary = {p['arxiv_id'] for p in storage.get_papers_needing_summary()}
    
    papers_data = []
    for paper in papers:
        s = serialize_paper(paper)
        s["summary_status"] = "PENDING" if s["arxiv_id"] in needing_summary else "COMPLETED"
        papers_data.append(s)
    return {"papers": papers_data}

@app.get("/api/papers/{arxiv_id}")
def get_paper_detail(arxiv_id: str):
    paper = storage.get_paper_by_arxiv_id(arxiv_id)
    if not paper:
        # Fallback to mock for test or default values if not found in db
        return serialize_paper({
            "arxiv_id": arxiv_id,
            "title": f"Paper Title for {arxiv_id}",
            "authors": "Unknown Authors",
            "abstract": "Abstract not available in DB.",
            "pdf_text": "Full PDF text not available.",
            "summary": "No summary generated.",
            "published_date": None,
            "categories": "cs.AI"
        })
    return serialize_paper(paper)

@app.get("/api/search")
def search_papers(q: str):
    # Semantic Search
    raw_results = storage.search_similar(q, n_results=10)
    results = []
    for r in raw_results:
        arxiv_id = r.get("arxiv_id")
        paper = storage.get_paper_by_arxiv_id(arxiv_id)
        if paper:
            results.append(serialize_paper(paper))
    
    # Fallback to SQL Search if no results from vector DB
    if not results:
        with storage.Session() as session:
            from storage.models import Paper
            sql_papers = session.query(Paper).filter(Paper.title.like(f"%{q}%") | Paper.abstract.like(f"%{q}%")).all()
            for p in sql_papers:
                results.append(serialize_paper(p))
    return {"results": results}

@app.post("/api/papers/{arxiv_id}/intro")
def get_paper_intro(arxiv_id: str):
    paper_record = storage.get_paper_by_arxiv_id(arxiv_id)
    if not paper_record:
        raise HTTPException(status_code=404, detail=f"Paper with ID '{arxiv_id}' was not found in storage.")

    serialized = serialize_paper(paper_record)
    from agent.summarizer import SummarizationAgent
    summarizer = SummarizationAgent(storage)
    intro = summarizer.tutor_intro(serialized)
    return {"answer": intro, "paper": serialized}

@app.post("/api/ask")
def ask_paper(req: AskRequest):
    arxiv_id = req.arxiv_id
    if not arxiv_id:
        all_papers = storage.get_all_papers()
        if all_papers:
            arxiv_id = serialize_paper(all_papers[0])["arxiv_id"]
        else:
            raise HTTPException(status_code=404, detail="No papers currently stored in the database.")

    paper_record = storage.get_paper_by_arxiv_id(arxiv_id)
    if not paper_record:
        raise HTTPException(status_code=404, detail=f"Paper with ID '{arxiv_id}' was not found in storage.")

    serialized = serialize_paper(paper_record)
    question = req.question or req.query
    if not question:
        raise HTTPException(status_code=400, detail="A question or query is required.")

    from agent.summarizer import SummarizationAgent
    summarizer = SummarizationAgent(storage)
    explanation = summarizer.explain_paper(serialized, question, history=req.history)
    return {"answer": explanation, "paper": serialized}

class ArxivSearchRequest(BaseModel):
    query: str

@app.post("/api/arxiv/search")
def search_arxiv_external(req: ArxivSearchRequest):
    if not req.query.trim() if hasattr(req.query, 'trim') else not req.query.strip():
        return {"results": []}
    from ingestion.arxiv_client import ArxivClient
    client = ArxivClient()
    raw_papers = client.search(req.query.strip(), max_results=5)
    formatted = []
    for p in raw_papers:
        formatted.append({
            "arxiv_id": p.get("arxiv_id"),
            "title": p.get("title"),
            "authors": p.get("authors"),
            "abstract": p.get("abstract"),
            "pdf_url": p.get("pdf_url"),
            "published_date": str(p.get("published_date")),
            "categories": p.get("categories")
        })
    return {"results": formatted}

class ArxivIngestRequest(BaseModel):
    arxiv_id: str
    title: str = ""
    authors: str = ""
    abstract: str = ""
    pdf_url: str = ""
    categories: str = ""

@app.post("/api/arxiv/ingest")
def ingest_arxiv_paper(req: ArxivIngestRequest):
    paper_dict = {
        "arxiv_id": req.arxiv_id,
        "title": req.title or req.arxiv_id,
        "authors": req.authors or "Unknown",
        "abstract": req.abstract or "",
        "pdf_url": req.pdf_url or f"https://arxiv.org/pdf/{req.arxiv_id}.pdf",
        "categories": req.categories or "cs.AI",
        "source_url": f"https://arxiv.org/abs/{req.arxiv_id}"
    }
    # Extract PDF text if possible
    try:
        from ingestion.pdf_extractor import PDFExtractor
        extractor = PDFExtractor()
        paper_dict["pdf_text"] = extractor.extract(paper_dict["pdf_url"])
    except Exception as e:
        paper_dict["pdf_text"] = ""

    storage.upsert_paper(paper_dict)
    
    # Generate initial summary
    try:
        from agent.summarizer import SummarizationAgent
        summarizer = SummarizationAgent(storage)
        summary = summarizer.summarize_paper(
            title=paper_dict["title"],
            authors=paper_dict["authors"],
            abstract=paper_dict["abstract"],
            pdf_text=paper_dict["pdf_text"]
        )
        if summary:
            storage.save_successful_summary(req.arxiv_id, summary)
    except Exception:
        pass

    stored = storage.get_paper_by_arxiv_id(req.arxiv_id)
    return {"status": "SUCCESS", "paper": serialize_paper(stored or paper_dict)}

@app.post("/api/upload")
async def upload_paper(
    title: str = Form(""), 
    author: str = Form(""), 
    field: str = Form(""), 
    file: UploadFile = File(...)
):
    run_id = f"#RR-ING-{datetime.datetime.now().strftime('%H%M%S')}"
    content = await file.read()
    
    active_tasks[run_id] = {"status": "Queued", "progress": 10}
    await extract_queue.put({
        "run_id": run_id,
        "arxiv_id": file.filename,
        "title": title,
        "author": author,
        "field": field,
        "content": content
    })
    
    return {
        "status": "ACCEPTED",
        "message": f"Successfully queued {file.filename} for ingestion.",
        "run_id": run_id
    }

import asyncio
import fitz

active_tasks = {}
extract_queue = asyncio.Queue()
summary_queue = asyncio.Queue()

async def extraction_worker():
    while True:
        try:
            task = await extract_queue.get()
            run_id = task["run_id"]
            arxiv_id = task["arxiv_id"]
            content = task["content"]
            
            active_tasks[run_id]["progress"] = 30
            active_tasks[run_id]["status"] = "Extracting Text"
            
            doc = fitz.open(stream=content, filetype="pdf")
            text = ""
            for i, page in enumerate(doc):
                if i >= 2: break
                text += page.get_text()
            
            paper = storage.get_paper_by_arxiv_id(arxiv_id)
            if paper:
                paper["pdf_text"] = text[:3000]
                storage.upsert_paper(paper)
            else:
                storage.upsert_paper({"arxiv_id": arxiv_id, "title": task["title"] or arxiv_id, "authors": task["author"], "categories": task["field"], "pdf_text": text[:3000]})
            
            active_tasks[run_id]["progress"] = 60
            active_tasks[run_id]["status"] = "Queuing Summary"
            
            await summary_queue.put({"run_id": run_id, "arxiv_id": arxiv_id, "text": text[:3000]})
            extract_queue.task_done()
        except Exception as e:
            if run_id in active_tasks:
                active_tasks[run_id]["status"] = f"Failed: {e}"
                active_tasks[run_id]["progress"] = 100
            extract_queue.task_done()

async def summary_worker():
    while True:
        try:
            task = await summary_queue.get()
            run_id = task["run_id"]
            arxiv_id = task["arxiv_id"]
            text = task["text"]
            
            active_tasks[run_id]["progress"] = 80
            active_tasks[run_id]["status"] = "Generating Summary"
            
            await asyncio.sleep(2) # Placeholder for AI
            
            if len(text) < 50:
                storage.update_summary(arxiv_id, "STATUS_HOLD")
                active_tasks[run_id]["status"] = "Summary Failed - Status Hold"
            else:
                summary = f"<summary>\nAI generated summary based on {len(text)} chars.\n</summary>\n<bullet points>\n- Point 1\n- Point 2\n</bullet points>\n<results/conclusion>\nConclusion here.\n</results/conclusion>"
                storage.save_successful_summary(arxiv_id, summary)
                active_tasks[run_id]["status"] = "Completed"
                
            active_tasks[run_id]["progress"] = 100
            summary_queue.task_done()
        except Exception:
            storage.update_summary(arxiv_id, "STATUS_HOLD")
            active_tasks[run_id]["status"] = f"Failed - Status Hold"
            active_tasks[run_id]["progress"] = 100
            summary_queue.task_done()

from fastapi.responses import JSONResponse

@app.on_event("startup")
async def startup_event():
    storage.cleanup_orphaned_runs()
    asyncio.create_task(extraction_worker())
    asyncio.create_task(summary_worker())

@app.get("/api/pipeline")
def get_pipeline():
    needing_summary = storage.get_papers_needing_summary()
    return {
        "status": "RUNNING",
        "pending_tasks": len(needing_summary),
        "last_run": datetime.datetime.now().isoformat()
    }

@app.post("/api/pipeline/run")
async def run_pipeline():
    if storage.is_pipeline_running() or any(t.get("progress", 100) < 100 for t in active_tasks.values()):
        return JSONResponse(status_code=409, content={"status": "REJECTED", "message": "A pipeline sequence is already running"})
        
    db_id = storage.create_run_log(status="Starting Ingestion...", notes="Full Ingestion sequence started")
    run_id = str(db_id)
    active_tasks[run_id] = {"status": "Starting Ingestion...", "progress": 0}
    
    async def _run_pipeline_bg(log_id: int, task_id: str):
        try:
            from ingestion.pipeline import IngestionPipeline
            from ingestion.updater import UpdateChecker
            from agent.summarizer import SummarizationAgent
            from utils.event_bus import init_event_bus
            import asyncio
            
            session = storage.get_session()
            event_bus = init_event_bus(session)
            event_bus.set_run_id(f"run_log_{log_id}")
            
            active_tasks[task_id]["status"] = "Running Ingestion Pipeline..."
            active_tasks[task_id]["progress"] = 10
            storage.update_run_log(log_id, status="Running Ingestion Pipeline...", notes="Running Ingestion Pipeline...")
            
            pipeline = IngestionPipeline()
            result = await asyncio.to_thread(pipeline.run, ["deep learning", "machine learning"])
            
            active_tasks[task_id]["status"] = "Checking for Updates..."
            active_tasks[task_id]["progress"] = 60
            storage.update_run_log(log_id, status="Checking for Updates...", notes="Checking for Updates...")
            
            summarizer = SummarizationAgent(storage)
            updater = UpdateChecker(storage, summarizer)
            await asyncio.to_thread(updater.check_for_updates)
            
            found = result.get("found", 0) if isinstance(result, dict) else 0
            inserted = result.get("inserted", 0) if isinstance(result, dict) else 0
            skipped = result.get("skipped", 0) if isinstance(result, dict) else 0
            rejected = result.get("rejected", 0) if isinstance(result, dict) else 0
            
            active_tasks[task_id]["status"] = "Completed"
            active_tasks[task_id]["progress"] = 100
            storage.update_run_log(
                log_id,
                status="Completed",
                papers_found=found,
                papers_inserted=inserted,
                papers_skipped=skipped,
                papers_rejected=rejected,
                notes="Ingestion sequence completed"
            )
            event_bus.emit(
                event_type='run_completed',
                correlation_id='system',
                source='scheduler',
                severity='INFO',
                metadata={'status': 'Completed', 'run_id': f"run_log_{log_id}", 'result': result}
            )
            session.close()
        except Exception as e:
            active_tasks[task_id]["status"] = f"Failed: {e}"
            active_tasks[task_id]["progress"] = 100
            storage.update_run_log(log_id, status=f"Failed: {e}", notes=str(e))
            try:
                event_bus.emit(
                    event_type='run_failed',
                    correlation_id='system',
                    source='scheduler',
                    severity='ERROR',
                    metadata={'error': str(e), 'run_id': f"run_log_{log_id}"}
                )
                session.close()
            except Exception:
                pass
            
    asyncio.create_task(_run_pipeline_bg(db_id, run_id))
    return {"status": "ACCEPTED", "message": "Pipeline ingestion sequence triggered.", "run_id": run_id}

@app.post("/api/pipeline/repair")
async def repair_pipeline():
    if storage.is_pipeline_running() or any(t.get("progress", 100) < 100 for t in active_tasks.values()):
        return JSONResponse(status_code=409, content={"status": "REJECTED", "message": "A pipeline sequence is already running"})
        
    db_id = storage.create_run_log(status="Starting Repair...", notes="Repair sequence started")
    run_id = str(db_id)
    active_tasks[run_id] = {"status": "Starting Repair...", "progress": 0}
    
    async def _run_repair_bg(log_id: int, task_id: str):
        try:
            from agent.summarizer import SummarizationAgent
            from utils.event_bus import init_event_bus
            import asyncio
            
            session = storage.get_session()
            event_bus = init_event_bus(session)
            event_bus.set_run_id(f"run_log_{log_id}")
            
            active_tasks[task_id]["status"] = "Repairing Missing Summaries..."
            active_tasks[task_id]["progress"] = 20
            storage.update_run_log(log_id, status="Repairing Missing Summaries...", notes="Repairing Missing Summaries...")
            
            summarizer = SummarizationAgent(storage)
            repaired = await asyncio.to_thread(summarizer.repair_missing_summaries, storage)
            
            active_tasks[task_id]["status"] = "Completed"
            active_tasks[task_id]["progress"] = 100
            storage.update_run_log(
                log_id,
                status="Completed",
                papers_updated=repaired or 0,
                notes=f"Repaired {repaired} summaries"
            )
            event_bus.emit(
                event_type='run_completed',
                correlation_id='system',
                source='scheduler',
                severity='INFO',
                metadata={'status': 'Completed', 'run_id': f"run_log_{log_id}", 'repaired': repaired}
            )
            session.close()
        except Exception as e:
            active_tasks[task_id]["status"] = f"Failed: {e}"
            active_tasks[task_id]["progress"] = 100
            storage.update_run_log(log_id, status=f"Failed: {e}", notes=str(e))
            try:
                event_bus.emit(
                    event_type='run_failed',
                    correlation_id='system',
                    source='scheduler',
                    severity='ERROR',
                    metadata={'error': str(e), 'run_id': f"run_log_{log_id}"}
                )
                session.close()
            except Exception:
                pass

    asyncio.create_task(_run_repair_bg(db_id, run_id))
    return {"status": "ACCEPTED", "message": "Repair sequence triggered.", "run_id": run_id}

@app.get("/api/pipeline/history")
def get_pipeline_history():
    return {"history": storage.get_all_run_logs()}

@app.get("/api/pipeline/progress/{run_id}")
def get_pipeline_progress(run_id: str):
    if run_id in active_tasks:
        return active_tasks[run_id]
    return {"status": "Not Found", "progress": 0}

class SavedQueryRequest(BaseModel):
    query_text: str

@app.get("/api/queries")
def get_queries():
    return {
        "queries": storage.get_saved_queries(),
        "metrics": storage.get_saved_queries_metrics()
    }

@app.post("/api/queries")
def add_query(req: SavedQueryRequest):
    success = storage.add_saved_query(req.query_text)
    if not success:
        return {"status": "ERROR", "message": "Query already exists"}
    return {"status": "SUCCESS", "message": "Query saved successfully"}

@app.delete("/api/queries/{query_id}")
def delete_query(query_id: int):
    success = storage.delete_saved_query(query_id)
    if not success:
        return {"status": "ERROR", "message": "Query not found"}
    return {"status": "SUCCESS", "message": "Query deleted successfully"}
