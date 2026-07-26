from datetime import datetime, timezone

from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker


class Base(DeclarativeBase):
    pass


class Paper(Base):
    __tablename__ = "papers"

    id = Column(Integer, primary_key=True, autoincrement=True)
    arxiv_id = Column(String(50), unique=True, nullable=False, index=True)
    title = Column(String(500), nullable=False)
    authors = Column(Text)
    abstract = Column(Text)
    source_url = Column(String(500))
    pdf_url = Column(String(500))
    categories = Column(Text)
    pdf_text = Column(Text)
    summary = Column(Text, nullable=True)
    published_date = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    updated_date = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    version = Column(Integer, default=1)
    citation_count = Column(Integer, default=0)
    is_archival = Column(Boolean, default=False)
    created_at = Column(DateTime, default=lambda: datetime.utcnow())
    ingested_at = Column(DateTime, default=lambda: datetime.utcnow())
    summary_updated_at = Column(DateTime, nullable=True)
    last_checked = Column(DateTime, nullable=True)


class RunLog(Base):
    __tablename__ = "run_logs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    run_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    status = Column(String(50))
    papers_found = Column(Integer, default=0)
    papers_inserted = Column(Integer, default=0)
    papers_updated = Column(Integer, default=0)
    papers_skipped = Column(Integer, default=0)
    papers_rejected = Column(Integer, default=0)
    notes = Column(Text, nullable=True)


class TokenUsage(Base):
    __tablename__ = "token_usage"

    id = Column(Integer, primary_key=True, autoincrement=True)
    date = Column(String(10), unique=True, nullable=False, index=True) # 'YYYY-MM-DD'
    tokens_used = Column(Integer, default=0)


class SavedQuery(Base):
    __tablename__ = "saved_queries"

    id = Column(Integer, primary_key=True, autoincrement=True)
    query_text = Column(String(500), unique=True, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.utcnow())
