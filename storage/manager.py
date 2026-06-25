import os
from datetime import datetime

import chromadb
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from storage.models import Base, Paper, RunLog


class StorageManager:
    def __init__(self, db_path="storage/radar.db", chroma_path="chroma_store"):
        self.db_path = db_path
        self.chroma_path = chroma_path

        # Create directories if they don't exist
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        os.makedirs(chroma_path, exist_ok=True)

        # Create SQLite engine
        self.engine = create_engine(f"sqlite:///{db_path}")
        Base.metadata.create_all(self.engine)

        # Create sessionmaker
        self.Session = sessionmaker(bind=self.engine)

        # Initialize ChromaDB
        self.client = chromadb.PersistentClient(path=chroma_path)
        self.collection = self.client.get_or_create_collection(
            name="paper_embeddings",
            metadata={"hnsw:space": "cosine"}
        )

    def upsert_paper(self, paper_dict: dict) -> bool:
        session = self.Session()
        try:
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
        finally:
            session.close()

    def get_paper_by_arxiv_id(self, arxiv_id: str) -> dict | None:
        session = self.Session()
        try:
            paper = session.query(Paper).filter(Paper.arxiv_id == arxiv_id).first()
            if paper is None:
                return None
            return {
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
                "created_at": paper.created_at,
                "last_checked": paper.last_checked,
            }
        finally:
            session.close()

    def paper_exists(self, arxiv_id: str) -> bool:
        session = self.Session()
        try:
            paper = session.query(Paper).filter(Paper.arxiv_id == arxiv_id).first()
            return paper is not None
        finally:
            session.close()

    def log_run(
        self,
        status: str,
        papers_found=0,
        papers_inserted=0,
        papers_updated=0,
        papers_skipped=0,
        notes=None
    ):
        session = self.Session()
        try:
            log = RunLog(
                status=status,
                papers_found=papers_found,
                papers_inserted=papers_inserted,
                papers_updated=papers_updated,
                papers_skipped=papers_skipped,
                notes=notes
            )
            session.add(log)
            session.commit()
        finally:
            session.close()

    def get_all_arxiv_ids(self) -> list[str]:
        session = self.Session()
        try:
            papers = session.query(Paper).all()
            return [paper.arxiv_id for paper in papers]
        finally:
            session.close()

    def get_papers_needing_summary(self) -> list[dict]:
        session = self.Session()
        try:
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
                }
                for paper in papers
            ]
        finally:
            session.close()

    def search_similar(self, query_text: str, n_results=5) -> list[dict]:
        results = self.collection.query(
            query_texts=[query_text],
            n_results=n_results
        )
        if not results["metadatas"]:
            return []

        # Combine metadata with distances
        metadatas = results["metadatas"][0]
        distances = results.get("distances", [])

        combined = []
        for i, metadata in enumerate(metadatas):
            item = dict(metadata)
            if i < len(distances):
                item["distance"] = distances[i]
            combined.append(item)

        return combined

    def get_papers_for_update_check(self, older_than_days: int = 30) -> list[dict]:
        from datetime import datetime, timedelta

        cutoff = datetime.utcnow() - timedelta(days=older_than_days)
        session = self.Session()
        try:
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
        finally:
            session.close()

    def update_last_checked(self, arxiv_id: str):
        from datetime import datetime

        session = self.Session()
        try:
            paper = session.query(Paper).filter(Paper.arxiv_id == arxiv_id).first()
            if paper:
                paper.last_checked = datetime.utcnow()
                session.commit()
        finally:
            session.close()
