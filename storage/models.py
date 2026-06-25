from datetime import datetime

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
    pdf_text = Column(Text)
    summary = Column(Text, nullable=True)
    source_url = Column(String(500))
    published_date = Column(DateTime, default=lambda: datetime.utcnow())
    updated_date = Column(DateTime, default=lambda: datetime.utcnow())
    version = Column(Integer, default=1)
    citation_count = Column(Integer, default=0)
    is_archival = Column(Boolean, default=False)
    created_at = Column(DateTime, default=lambda: datetime.utcnow())
    last_checked = Column(DateTime, nullable=True)


class RunLog(Base):
    __tablename__ = "run_logs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    run_at = Column(DateTime, default=lambda: datetime.utcnow())
    status = Column(String(50))
    papers_found = Column(Integer, default=0)
    papers_inserted = Column(Integer, default=0)
    papers_updated = Column(Integer, default=0)
    papers_skipped = Column(Integer, default=0)
    notes = Column(Text, nullable=True)
