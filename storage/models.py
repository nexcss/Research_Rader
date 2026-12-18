from datetime import datetime, date, timezone
from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, JSON, ForeignKey, Index, Float, Date
from sqlalchemy.orm import DeclarativeBase, relationship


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
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    ingested_at = Column(DateTime, default=lambda: datetime.utcnow())
    summary_updated_at = Column(DateTime, nullable=True)
    last_checked = Column(DateTime, nullable=True)

    # NEW AUDIT COLUMNS:
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, index=True)
    created_run_id = Column(String(256))
    dedup_status = Column(String(32), default='new', index=True)
    duplicate_of_id = Column(Integer, ForeignKey('papers.id'), nullable=True)
    version_count = Column(Integer, default=1)

    __table_args__ = (
        Index('idx_created_run_id', 'created_run_id'),
        Index('idx_dedup_status_date', 'dedup_status', 'created_at'),
    )


class Event(Base):
    """Immutable event log for all pipeline operations."""
    __tablename__ = 'events'

    id = Column(Integer, primary_key=True)
    run_id = Column(String(256), nullable=False, index=True)
    correlation_id = Column(String(256), nullable=False, index=True)
    event_type = Column(String(128), nullable=False, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    source = Column(String(128))  # 'arxiv', 'semantic_scholar', 'dedup', 'summarization', 'scheduler'
    paper_id = Column(Integer, ForeignKey('papers.id'), nullable=True, index=True)
    event_metadata = Column("metadata", JSON, default={})  # Flexible event-specific data
    severity = Column(String(16), default='INFO')  # 'INFO', 'WARNING', 'ERROR'

    paper = relationship("Paper", backref="events")

    __table_args__ = (
        Index('idx_run_timestamp', 'run_id', 'timestamp'),
        Index('idx_correlation', 'correlation_id', 'timestamp'),
        Index('idx_event_severity', 'event_type', 'severity'),
    )

    def to_dict(self):
        return {
            'id': self.id,
            'run_id': self.run_id,
            'correlation_id': self.correlation_id,
            'event_type': self.event_type,
            'timestamp': self.timestamp.isoformat() if self.timestamp else None,
            'source': self.source,
            'paper_id': self.paper_id,
            'metadata': self.event_metadata,
            'severity': self.severity,
        }


class AuditLog(Base):
    """Track who/what/when data changes."""
    __tablename__ = 'audit_log'

    id = Column(Integer, primary_key=True)
    entity_type = Column(String(128), nullable=False)  # 'paper', 'summary', 'embedding'
    entity_id = Column(Integer, nullable=False)
    change_type = Column(String(16), nullable=False)  # 'INSERT', 'UPDATE', 'DELETE'
    changed_fields = Column(JSON, default={})  # {field_name: {old: x, new: y}, ...}
    changed_by = Column(String(256), default='system')  # 'dedup_engine', 'summarizer', 'scheduler'
    changed_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    run_id = Column(String(256), nullable=True, index=True)  # Link to pipeline run

    __table_args__ = (
        Index('idx_entity', 'entity_type', 'entity_id'),
        Index('idx_changed_at_entity', 'changed_at', 'entity_type'),
        Index('idx_run_id', 'run_id'),
    )

    def to_dict(self):
        return {
            'id': self.id,
            'entity_type': self.entity_type,
            'entity_id': self.entity_id,
            'change_type': self.change_type,
            'changed_fields': self.changed_fields,
            'changed_by': self.changed_by,
            'changed_at': self.changed_at.isoformat() if self.changed_at else None,
            'run_id': self.run_id,
        }


class MetricsDaily(Base):
    """Pre-aggregated daily metrics for fast dashboard queries."""
    __tablename__ = 'metrics_daily'

    date = Column(Date, primary_key=True, index=True)
    papers_discovered = Column(Integer, default=0)
    papers_deduplicated = Column(Integer, default=0)
    papers_summarized = Column(Integer, default=0)
    papers_updated = Column(Integer, default=0)
    errors_count = Column(Integer, default=0)
    warnings_count = Column(Integer, default=0)
    run_success = Column(Boolean, nullable=True)
    avg_processing_time_seconds = Column(Float, nullable=True)
    sources_queried = Column(JSON, default={})  # {arxiv: 5, semantic_scholar: 3}

    def to_dict(self):
        return {
            'date': self.date.isoformat() if self.date else None,
            'papers_discovered': self.papers_discovered,
            'papers_deduplicated': self.papers_deduplicated,
            'papers_summarized': self.papers_summarized,
            'papers_updated': self.papers_updated,
            'errors_count': self.errors_count,
            'warnings_count': self.warnings_count,
            'run_success': self.run_success,
            'avg_processing_time_seconds': self.avg_processing_time_seconds,
            'sources_queried': self.sources_queried,
        }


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
    date = Column(String(10), unique=True, nullable=False, index=True)  # 'YYYY-MM-DD'
    tokens_used = Column(Integer, default=0)


class SavedQuery(Base):
    __tablename__ = "saved_queries"

    id = Column(Integer, primary_key=True, autoincrement=True)
    query_text = Column(String(500), unique=True, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.utcnow())

