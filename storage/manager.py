import os
from datetime import datetime, timezone
from pathlib import Path

try:
    import chromadb
except ImportError:
    chromadb = None
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker

from storage.models import Base, Paper, RunLog, TokenUsage
from utils.logger import get_logger


_PROJECT_ROOT = Path(__file__).parent.parent


class StorageManager:
    def __init__(self, db_path=None, chroma_path=None):
        if chroma_path is None:
            chroma_path = str(_PROJECT_ROOT / "chroma_store")
        self.logger = get_logger("storage.manager")
        if db_path is None:
            db_path = str(_PROJECT_ROOT / "storage" / "radar.db")
        
        self.db_path = db_path
        
        # Create directories if they don't exist
        os.makedirs(os.path.dirname(db_path), exist_ok=True)

        # Create SQLite engine
        self.engine = create_engine(f"sqlite:///{db_path}")

        @event.listens_for(self.engine, "connect")
        def set_wal_mode(dbapi_conn, connection_record):
            dbapi_conn.execute("PRAGMA journal_mode=WAL")
            dbapi_conn.execute("PRAGMA synchronous=NORMAL")

        Base.metadata.create_all(self.engine)

        # Create sessionmaker
        self.Session = sessionmaker(bind=self.engine)

        # Initialize ChromaDB (embedded, no server required)
        self.client = chromadb.PersistentClient(path=chroma_path)
        self.collection = self.client.get_or_create_collection(
            name="paper_embeddings",
            metadata={"hnsw:space": "cosine"}
        )

    def get_session(self):
        """Get a new SQLAlchemy session."""
        return self.Session()

    def get_papers_missing_summaries(self) -> list[dict]:
        with self.Session() as session:
            papers = session.query(Paper).filter(
                Paper.summary == None
            ).all()
            return [p.__dict__ for p in papers]

    def update_summary(self, arxiv_id: str, summary: str):
        with self.Session() as session:
            paper = session.query(Paper).filter_by(arxiv_id=arxiv_id).first()
            if paper:
                paper.summary = summary
                paper.summary_updated_at = datetime.now(timezone.utc)
                session.commit()
                self.logger.info(f"Updated summary for {arxiv_id}")

    def save_successful_summary(self, arxiv_id: str, summary: str):
        with self.Session() as session:
            paper = session.query(Paper).filter_by(arxiv_id=arxiv_id).first()
            if paper:
                paper.summary = summary
                paper.pdf_text = None
                paper.summary_updated_at = datetime.now(timezone.utc)
                session.commit()
                self.logger.info(f"Saved successful summary for {arxiv_id}")

    def get_papers_with_status_hold(self) -> list[dict]:
        with self.Session() as session:
            papers = session.query(Paper).filter(
                Paper.summary == "STATUS_HOLD"
            ).all()
            return [p.__dict__ for p in papers]

    def upsert_paper(self, paper_dict: dict) -> bool:
        with self.Session() as session:
            arxiv_id = paper_dict["arxiv_id"]

            # Check if paper exists
            existing = session.query(Paper).filter(Paper.arxiv_id == arxiv_id).first()

            if existing:
                # Update existing paper (except id and created_at)
                for key, value in paper_dict.items():
                    if key not in ["id", "created_at"]:
                        setattr(existing, key, value)
                session.commit()
                return False
            else:
                # Insert new paper
                paper = Paper(**paper_dict)
                session.add(paper)
                session.commit()

                # Add embedding to ChromaDB
                document = f"{paper_dict['title']} {paper_dict.get('abstract', '')}"
                metadata = {"arxiv_id": arxiv_id, "title": paper_dict["title"]}
                self.collection.add(
                    ids=[arxiv_id],
                    documents=[document],
                    metadatas=[metadata]
                )

                return True

    def get_paper_by_arxiv_id(self, arxiv_id: str) -> dict | None:
        with self.Session() as session:
            paper = session.query(Paper).filter(Paper.arxiv_id == arxiv_id).first()
            if paper is None:
                return None
            
            paper_dict = paper.__dict__
            paper_dict.pop('_sa_instance_state', None)
            return paper_dict

    def paper_exists(self, arxiv_id: str) -> bool:
        with self.Session() as session:
            paper = session.query(Paper).filter(Paper.arxiv_id == arxiv_id).first()
            return paper is not None

    def create_run_log(self, status: str = "RUNNING", notes: str = None) -> int:
        with self.Session() as session:
            log = RunLog(
                status=status,
                notes=notes,
                run_at=datetime.now(timezone.utc)
            )
            session.add(log)
            session.commit()
            return log.id

    def update_run_log(
        self,
        log_id: int,
        status: str,
        papers_found: int = 0,
        papers_inserted: int = 0,
        papers_updated: int = 0,
        papers_skipped: int = 0,
        papers_rejected: int = 0,
        notes: str = None
    ) -> bool:
        with self.Session() as session:
            log = session.query(RunLog).filter(RunLog.id == log_id).first()
            if not log:
                return False
            log.status = status
            log.papers_found = papers_found
            log.papers_inserted = papers_inserted
            log.papers_updated = papers_updated
            log.papers_skipped = papers_skipped
            log.papers_rejected = papers_rejected
            if notes is not None:
                log.notes = notes
            session.commit()
            return True

    def is_pipeline_running(self) -> bool:
        with self.Session() as session:
            active = session.query(RunLog).filter(
                RunLog.status.like("Starting%") | 
                RunLog.status.like("Running%") | 
                RunLog.status.like("Repairing%") |
                RunLog.status.like("Checking%") |
                (RunLog.status == "RUNNING")
            ).first()
            return active is not None

    def cleanup_orphaned_runs(self) -> int:
        with self.Session() as session:
            orphaned = session.query(RunLog).filter(
                RunLog.status.like("Starting%") | 
                RunLog.status.like("Running%") | 
                RunLog.status.like("Repairing%") |
                RunLog.status.like("Checking%") |
                (RunLog.status == "RUNNING")
            ).all()
            for log in orphaned:
                log.status = "FAILED: Interrupted by server restart"
            session.commit()
            return len(orphaned)

    def log_run(
        self,
        status: str,
        papers_found=0,
        papers_inserted=0,
        papers_updated=0,
        papers_skipped=0,
        papers_rejected=0,
        notes=None
    ):
        with self.Session() as session:
            log = RunLog(
                status=status,
                papers_found=papers_found,
                papers_inserted=papers_inserted,
                papers_updated=papers_updated,
                papers_skipped=papers_skipped,
                papers_rejected=papers_rejected,
                notes=notes
            )
            session.add(log)
            session.commit()
            return log.id

    def get_all_run_logs(self, limit: int = 10) -> list[dict]:
        with self.Session() as session:
            logs = (
                session.query(RunLog)
                .order_by(RunLog.run_at.desc())
                .limit(limit)
                .all()
            )
            return [
                {
                    "id": log.id,
                    "run_at": log.run_at,
                    "status": log.status,
                    "papers_found": log.papers_found,
                    "papers_inserted": log.papers_inserted,
                    "papers_updated": log.papers_updated,
                    "papers_skipped": log.papers_skipped,
                    "notes": log.notes,
                }
                for log in logs
            ]

    def get_all_arxiv_ids(self) -> list[str]:
        with self.Session() as session:
            papers = session.query(Paper).all()
            return [paper.arxiv_id for paper in papers]

    def get_papers_needing_summary(self) -> list[dict]:
        with self.Session() as session:
            papers = session.query(Paper).filter(Paper.summary == None).all()
            return [
                {
                    "id": paper.id,
                    "arxiv_id": paper.arxiv_id,
                    "title": paper.title,
                    "authors": paper.authors,
                    "abstract": paper.abstract,
                    "source_url": paper.source_url,
                    "published_date": paper.published_date,
                    "pdf_text": paper.pdf_text,
                }
                for paper in papers
            ]

    def search_similar(self, query_text: str, n_results=5) -> list[dict]:
        results = self.collection.query(
            query_texts=[query_text],
            n_results=n_results
        )
        if not results or not results.get("metadatas") or not results["metadatas"][0]:
            return []

        # Combine metadata with distances
        metadatas = results["metadatas"][0]
        distances = results.get("distances", [[]])[0]

        combined = []
        for i, metadata in enumerate(metadatas):
            item = dict(metadata)
            if i < len(distances):
                item["distance"] = distances[i]
            combined.append(item)

        return combined

    def get_papers_for_update_check(self, older_than_days: int = 30) -> list[dict]:
        from datetime import datetime, timedelta, timezone

        cutoff = datetime.now(timezone.utc) - timedelta(days=older_than_days)
        with self.Session() as session:
            papers = session.query(Paper).filter(
                (Paper.last_checked == None) | (Paper.last_checked < cutoff)
            ).all()
            return [
                {
                    "id": paper.id,
                    "arxiv_id": paper.arxiv_id,
                    "title": paper.title,
                    "authors": paper.authors,
                    "abstract": paper.abstract,
                    "pdf_text": paper.pdf_text,
                    "summary": paper.summary,
                    "source_url": paper.source_url,
                    "published_date": paper.published_date,
                    "updated_date": paper.updated_date,
                    "version": paper.version,
                    "citation_count": paper.citation_count,
                    "is_archival": paper.is_archival,
                    "last_checked": paper.last_checked,
                }
                for paper in papers
            ]

    def update_last_checked(self, arxiv_id: str):
        from datetime import datetime, timezone

        with self.Session() as session:
            paper = session.query(Paper).filter(Paper.arxiv_id == arxiv_id).first()
            if paper:
                paper.last_checked = datetime.now(timezone.utc)
                session.commit()

    def record_token_usage(self, tokens: int):
        from datetime import datetime
        today_str = datetime.now().strftime("%Y-%m-%d")

        with self.Session() as session:
            usage = session.query(TokenUsage).filter(TokenUsage.date == today_str).first()
            if usage:
                usage.tokens_used += tokens
            else:
                usage = TokenUsage(date=today_str, tokens_used=tokens)
                session.add(usage)
            session.commit()

    def get_today_token_usage(self) -> int:
        from datetime import datetime
        today_str = datetime.now().strftime("%Y-%m-%d")

        with self.Session() as session:
            usage = session.query(TokenUsage).filter(TokenUsage.date == today_str).first()
            return usage.tokens_used if usage else 0

    def get_papers_this_week(self) -> int:
        from datetime import datetime, timedelta, timezone
        cutoff = datetime.now(timezone.utc) - timedelta(days=7)
        with self.Session() as session:
            return session.query(Paper).filter(Paper.created_at >= cutoff).count()

    def get_monthly_token_usage(self) -> int:
        from datetime import datetime
        # Simple prefix match for the current month 'YYYY-MM'
        month_prefix = datetime.now().strftime("%Y-%m")
        with self.Session() as session:
            usages = session.query(TokenUsage).filter(TokenUsage.date.like(f"{month_prefix}%")).all()
            return sum(u.tokens_used for u in usages)

    def get_all_papers(self) -> list[dict]:
        with self.Session() as session:
            papers = session.query(Paper).all()
            result = []
            for paper in papers:
                p_dict = paper.__dict__.copy()
                p_dict.pop('_sa_instance_state', None)
                result.append(p_dict)
            return result

    def add_saved_query(self, query_text: str) -> bool:
        from storage.models import SavedQuery
        with self.Session() as session:
            existing = session.query(SavedQuery).filter(SavedQuery.query_text == query_text).first()
            if existing:
                return False
            new_q = SavedQuery(query_text=query_text)
            session.add(new_q)
            session.commit()
            return True

    def get_saved_queries(self) -> list[dict]:
        from storage.models import SavedQuery
        with self.Session() as session:
            queries = session.query(SavedQuery).all()
            result = []
            for q in queries:
                q_dict = q.__dict__.copy()
                q_dict.pop('_sa_instance_state', None)
                result.append(q_dict)
            return result

    def delete_saved_query(self, query_id: int) -> bool:
        from storage.models import SavedQuery
        with self.Session() as session:
            q = session.query(SavedQuery).filter(SavedQuery.id == query_id).first()
            if q:
                session.delete(q)
                session.commit()
                return True
            return False

    def get_daily_ingestion(self, days: int = 14) -> list[dict]:
        from datetime import datetime, timedelta, timezone
        from sqlalchemy import func
        now = datetime.now(timezone.utc)
        dates = [(now - timedelta(days=i)).strftime("%Y-%m-%d") for i in reversed(range(days))]
        with self.Session() as session:
            counts_by_date = dict(
                session.query(func.date(Paper.created_at), func.count(Paper.id))
                .filter(Paper.created_at >= (now - timedelta(days=days)))
                .group_by(func.date(Paper.created_at))
                .all()
            )
            result = []
            for d_str in dates:
                dt = datetime.strptime(d_str, "%Y-%m-%d")
                result.append({
                    "date": d_str,
                    "day": dt.strftime("%a").upper(),
                    "short_date": dt.strftime("%m/%d"),
                    "count": counts_by_date.get(d_str, 0)
                })
            return result

    def get_saved_queries_metrics(self) -> dict:
        import time
        from storage.models import SavedQuery
        with self.Session() as session:
            queries = session.query(SavedQuery).all()
            total_tracks = len(queries)

            start = time.perf_counter()
            self.search_similar("test query", n_results=1)
            latency_ms = max(1, round((time.perf_counter() - start) * 1000))

            total_hits = 0
            for q in queries:
                matches = len(self.search_similar(q.query_text, n_results=10))
                total_hits += matches

            return {
                "total_tracks": total_tracks,
                "daily_hits": total_hits,
                "latency_ms": latency_ms
            }

