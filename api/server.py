import os
import yaml
from pathlib import Path
from datetime import datetime, timezone
import asyncio
import fitz

from fastapi import FastAPI, HTTPException, File, Form, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from storage.manager import StorageManager
from utils.env_check import validate_env

_env_warnings = validate_env()

app = FastAPI(title="ResearchRadar API")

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

def load_config():
    config_path = Path(__file__).parent.parent / "config.yaml"
    if config_path.exists():
        with open(config_path, "r") as f:
            return yaml.safe_load(f)
    return {"queries": ["deep learning", "machine learning"]}

@app.get("/api/stats")
def get_stats():
    all_papers = storage.get_all_arxiv_ids()
    total_papers = len(all_papers)
    summarized = storage.get_summarized_count()
    this_week = storage.get_papers_this_week()
    monthly_tokens = storage.get_monthly_token_usage()
    daily_ingestion = storage.get_daily_ingestion(days=14)
    
    config = load_config()
    token_limit = config.get("pipeline", {}).get("token_limit", 100000)

    return {
        "total_papers": total_papers,
        "summarized": summarized,
        "this_week": this_week,
        "monthly_tokens": monthly_tokens,
        "token_limit": token_limit,
        "daily_ingestion": daily_ingestion,
        "categories": []
    }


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
        authors = paper.get("authors") or ""
        categories = paper.get("categories") or ""
        abstract = paper.get("abstract") or ""
        pdf_text = paper.get("pdf_text") or ""
        summary = paper.get("summary") or ""
        created_run_id = paper.get("created_run_id")
    else:
        published_date = paper.published_date
        created_at = paper.created_at
        arxiv_id = paper.arxiv_id
        title = paper.title
        authors = paper.authors or ""
        categories = paper.categories or ""
        abstract = paper.abstract or ""
        pdf_text = getattr(paper, "pdf_text", "") or ""
        summary = getattr(paper, "summary", "") or ""
        created_run_id = getattr(paper, "created_run_id", None)

    year = published_date.year if published_date else (created_at.year if created_at else None)
    published_str = published_date.strftime("%Y-%m-%d") if published_date else ""
    
    source_url = paper.get("source_url") if isinstance(paper, dict) else getattr(paper, "source_url", "")
    pdf_url = paper.get("pdf_url") if isinstance(paper, dict) else getattr(paper, "pdf_url", "")
    if not source_url and arxiv_id:
        source_url = f"https://arxiv.org/abs/{arxiv_id}"

    summary_status = "PENDING"
    if summary and summary != "STATUS_HOLD" and "Point 1" not in summary and "No summary" not in summary:
        summary_status = "COMPLETED"
    elif summary == "STATUS_HOLD":
        summary_status = "STATUS_HOLD"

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
        "summary_status": summary_status,
        "source_url": source_url,
        "pdf_url": pdf_url,
        "created_run_id": created_run_id
    }


@app.get("/api/papers")
def get_papers(run_id: str = None):
    papers = storage.get_all_papers()
    papers_data = []
    for paper in papers:
        s = serialize_paper(paper)
        if run_id and run_id != "all" and s.get("created_run_id") != run_id:
            continue
        papers_data.append(s)
    return {"papers": papers_data}


@app.get("/api/papers/{arxiv_id}")
def get_paper_detail(arxiv_id: str):
    paper = storage.get_paper_by_arxiv_id(arxiv_id)
    if not paper:
        raise HTTPException(status_code=404, detail=f"Paper with ID '{arxiv_id}' was not found in storage.")
    return serialize_paper(paper)


@app.get("/api/search")
def search_papers(q: str, run_id: str = None):
    raw_results = storage.search_similar(q, n_results=10)
    results = []
    seen_ids = set()
    for r in raw_results:
        arxiv_id = r.get("arxiv_id")
        paper = storage.get_paper_by_arxiv_id(arxiv_id)
        if paper:
            s = serialize_paper(paper)
            if run_id and run_id != "all" and s.get("created_run_id") != run_id:
                continue
            if arxiv_id not in seen_ids:
                seen_ids.add(arxiv_id)
                results.append(s)
    
    if not results:
        with storage.Session() as session:
            from storage.models import Paper
            query_filter = Paper.title.like(f"%{q}%") | Paper.abstract.like(f"%{q}%")
            sql_papers = session.query(Paper).filter(query_filter).all()
            for p in sql_papers:
                s = serialize_paper(p)
                if run_id and run_id != "all" and s.get("created_run_id") != run_id:
                    continue
                if s["arxiv_id"] not in seen_ids:
                    seen_ids.add(s["arxiv_id"])
                    results.append(s)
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
    if not req.query.strip():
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
            "published_date": str(p.get("published_date") or ""),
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
    published_date: str = ""


@app.post("/api/arxiv/ingest")
def ingest_arxiv_paper(req: ArxivIngestRequest):
    pub_date = None
    if req.published_date:
        try:
            pub_date = datetime.fromisoformat(req.published_date)
        except Exception:
            pass

    paper_dict = {
        "arxiv_id": req.arxiv_id,
        "title": req.title or req.arxiv_id,
        "authors": req.authors or "",
        "abstract": req.abstract or "",
        "pdf_url": req.pdf_url or f"https://arxiv.org/pdf/{req.arxiv_id}.pdf",
        "categories": req.categories or "",
        "source_url": f"https://arxiv.org/abs/{req.arxiv_id}",
        "published_date": pub_date
    }
    try:
        from ingestion.pdf_extractor import PDFExtractor
        extractor = PDFExtractor()
        paper_dict["pdf_text"] = extractor.extract(paper_dict["pdf_url"])
    except Exception:
        paper_dict["pdf_text"] = ""

    storage.upsert_paper(paper_dict)
    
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
    file: UploadFile = File(...)
):
    content = await file.read()
    arxiv_id = f"upload_{file.filename}_{int(datetime.now().timestamp())}"
    
    doc = fitz.open(stream=content, filetype="pdf")
    text = ""
    for i, page in enumerate(doc):
        if i >= 2: break
        text += page.get_text()

    # Extract metadata / published_date from metadata if possible
    meta = doc.metadata
    pub_date = None
    if meta.get("creationDate"):
        # try parsing PDF date format D:YYYYMMDDHHmm
        try:
            d_str = meta["creationDate"]
            cleaned = d_str.replace("D:", "").split("+")[0].split("Z")[0]
            pub_date = datetime.strptime(cleaned[:8], "%Y%m%d")
        except Exception:
            pass

    paper_dict = {
        "arxiv_id": arxiv_id,
        "title": meta.get("title") or file.filename,
        "authors": meta.get("author") or "",
        "abstract": "",
        "pdf_text": text[:3000],
        "summary": None, # leave NULL for later real summarization
        "published_date": pub_date
    }
    storage.upsert_paper(paper_dict)
    
    return {
        "status": "ACCEPTED",
        "message": f"Successfully uploaded {file.filename}.",
        "arxiv_id": arxiv_id
    }


class PipelineRunRequest(BaseModel):
    run_type: str = "NORMAL"
    query: str = ""


@app.post("/api/pipeline/run")
async def run_pipeline(req: PipelineRunRequest = None):
    run_type = req.run_type if req else "NORMAL"
    query = req.query if req else ""

    if storage.is_pipeline_running():
        return JSONResponse(status_code=409, content={"status": "REJECTED", "message": "A pipeline sequence is already running"})
        
    with storage.Session() as session:
        import uuid
        run_uuid = str(uuid.uuid4())
        db_id = storage.create_run_log(status="Running", notes=f"Pipeline {run_type} run started", run_type=run_type, query_text=query, run_id=run_uuid)
    
    async def _run_pipeline_bg(log_id: int):
        try:
            from ingestion.pipeline import IngestionPipeline
            pipeline = IngestionPipeline()
            await asyncio.to_thread(pipeline.run, run_type=run_type, query_text=query)
            storage.update_run_log(log_id, status="Completed")
        except Exception as e:
            storage.update_run_log(log_id, status=f"Failed: {e}")

    asyncio.create_task(_run_pipeline_bg(db_id))
    return {"status": "STARTED", "run_id": run_uuid}


@app.post("/api/pipeline/repair")
async def run_repair():
    if storage.is_pipeline_running():
        return JSONResponse(status_code=409, content={"status": "REJECTED", "message": "A pipeline sequence is already running"})
    with storage.Session() as session:
        import uuid
        run_uuid = str(uuid.uuid4())
        db_id = storage.create_run_log(status="Repairing", notes="Repair summaries started", run_id=run_uuid)

    async def _run_repair_bg(log_id: int):
        try:
            from agent.summarizer import SummarizationAgent
            agent = SummarizationAgent(storage)
            agent.repair_missing_summaries(storage)
            storage.update_run_log(log_id, status="Completed")
        except Exception as e:
            storage.update_run_log(log_id, status=f"Failed: {e}")

    asyncio.create_task(_run_repair_bg(db_id))
    return {"status": "STARTED", "run_id": run_uuid}


@app.get("/api/pipeline/history")
def get_pipeline_history():
    logs = storage.get_all_run_logs(limit=20)
    return {"history": logs}


@app.get("/api/pipeline/progress/{run_id}")
def get_pipeline_progress(run_id: str):
    with storage.Session() as session:
        from storage.models import RunLog
        log = None
        if run_id.isdigit():
            log = session.query(RunLog).filter(RunLog.id == int(run_id)).first()
        else:
            log = session.query(RunLog).filter(RunLog.run_id == run_id).first()
        
        if not log:
            return {"status": "Completed", "progress": 100}
        
        status = log.status
        progress = 100 if "Completed" in status or "Failed" in status else 50
        return {"status": status, "progress": progress}
