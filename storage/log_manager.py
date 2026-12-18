# storage/log_manager.py
"""
High-level API for querying logs and generating analytics.
"""

from sqlalchemy.orm import Session
from sqlalchemy import func, and_, or_
from storage.models import Event, AuditLog, MetricsDaily, Paper
from datetime import datetime, timedelta, date
from typing import List, Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)


class LogManager:
    """
    Query interface for event logs, audit trails, and metrics.
    
    Usage:
        log_mgr = LogManager(session)
        
        # Get all events from a run
        events = log_mgr.get_run_trace('run_2026-09-25_daily_ingest')
        
        # Trace a paper's complete history
        history = log_mgr.trace_paper(paper_id=42)
        
        # Get analytics for a date range
        metrics = log_mgr.get_metrics_range(
            start=datetime(2026, 9, 1),
            end=datetime(2026, 9, 25)
        )
    """
    
    def __init__(self, session: Session):
        self.session = session
    
    # ========================================================================
    # Run-Level Queries
    # ========================================================================
    
    def get_run_trace(self, run_id: str) -> List[Event]:
        """Get all events from a specific run, in chronological order."""
        return self.session.query(Event)\
            .filter(Event.run_id == run_id)\
            .order_by(Event.timestamp)\
            .all()
    
    def get_run_summary(self, run_id: str) -> Dict[str, Any]:
        """Get high-level summary of a run."""
        events = self.get_run_trace(run_id)
        
        if not events:
            return {'error': f'Run {run_id} not found'}
        
        papers_discovered = len([e for e in events if e.event_type == 'paper_discovered'])
        papers_deduplicated = len([e for e in events if e.event_type == 'paper_deduplicated'])
        summaries_generated = len([e for e in events if e.event_type == 'summary_generated'])
        errors = len([e for e in events if e.severity == 'ERROR'])
        warnings = len([e for e in events if e.severity == 'WARNING'])
        
        if events:
            duration = (events[-1].timestamp - events[0].timestamp).total_seconds()
        else:
            duration = 0
        
        return {
            'run_id': run_id,
            'total_events': len(events),
            'papers_discovered': papers_discovered,
            'papers_deduplicated': papers_deduplicated,
            'summaries_generated': summaries_generated,
            'errors': errors,
            'warnings': warnings,
            'first_event': events[0].timestamp.isoformat() if events else None,
            'last_event': events[-1].timestamp.isoformat() if events else None,
            'duration_seconds': duration,
        }
    
    def get_recent_runs(self, days: int = 30) -> List[Dict[str, Any]]:
        """Get summaries of recent runs."""
        cutoff = datetime.utcnow() - timedelta(days=days)
        
        runs = self.session.query(Event.run_id)\
            .filter(Event.timestamp >= cutoff)\
            .distinct()\
            .all()
        
        return [self.get_run_summary(r[0]) for r in runs]
    
    # ========================================================================
    # Paper-Level Queries (Tracing & Debugging)
    # ========================================================================
    
    def trace_paper(self, paper_id: int) -> Dict[str, Any]:
        """Get complete lifecycle of a paper (events + audit trail)."""
        
        # Get audit trail
        audit_entries = self.session.query(AuditLog)\
            .filter(and_(AuditLog.entity_type == 'paper', AuditLog.entity_id == paper_id))\
            .order_by(AuditLog.changed_at)\
            .all()
        
        # Get events mentioning this paper
        events = self.session.query(Event)\
            .filter(Event.paper_id == paper_id)\
            .order_by(Event.timestamp)\
            .all()
        
        # Get paper metadata
        paper = self.session.query(Paper).filter(Paper.id == paper_id).first()
        
        return {
            'paper_id': paper_id,
            'paper_title': paper.title if paper else 'Unknown',
            'audit_changes': [e.to_dict() for e in audit_entries],
            'events': [e.to_dict() for e in events],
            'total_events': len(events),
            'total_changes': len(audit_entries),
        }
    
    def debug_paper_lifecycle(self, paper_id: int) -> str:
        """Generate human-readable debug report for a paper."""
        
        history = self.trace_paper(paper_id)
        paper = self.session.query(Paper).filter(Paper.id == paper_id).first()
        
        report = f"""
╔════════════════════════════════════════════════════════════════╗
║                   PAPER LIFECYCLE DEBUG REPORT                ║
╚════════════════════════════════════════════════════════════════╝

Paper ID: {paper_id}
Title: {paper.title if paper else 'Unknown'}
arXiv ID: {paper.arxiv_id if paper else 'Unknown'}
Status: {paper.dedup_status if paper else 'Unknown'}

EVENTS ({len(history['events'])} total):
{self._format_events(history['events'])}

AUDIT TRAIL ({len(history['audit_changes'])} total):
{self._format_audit(history['audit_changes'])}

END REPORT
"""
        return report
    
    @staticmethod
    def _format_events(events: List[Dict]) -> str:
        """Format events for display."""
        if not events:
            return "  (no events)"
        
        lines = []
        for event in events:
            timestamp = event['timestamp'][:19] if event.get('timestamp') else '?'
            event_type = event.get('event_type', '')
            source = event.get('source', '') or 'unknown'
            severity = event.get('severity', '')
            lines.append(f"  [{timestamp}] {event_type:20s} ({source:12s}) - {severity}")
        
        return '\n'.join(lines)
    
    @staticmethod
    def _format_audit(changes: List[Dict]) -> str:
        """Format audit entries for display."""
        if not changes:
            return "  (no changes)"
        
        lines = []
        for change in changes:
            timestamp = change['changed_at'][:19] if change.get('changed_at') else '?'
            change_type = change.get('change_type', '')
            fields = change.get('changed_fields')
            
            lines.append(f"  [{timestamp}] {change_type}")
            if fields:
                if isinstance(fields, dict):
                    for field_name, field_change in fields.items():
                        if isinstance(field_change, dict) and 'old' in field_change:
                            old = field_change['old']
                            new = field_change['new']
                            lines.append(f"    - {field_name}: {old} → {new}")
                        else:
                            lines.append(f"    - {field_name}: {field_change}")
                else:
                    lines.append(f"    - {fields}")
        
        return '\n'.join(lines)
    
    # ========================================================================
    # Search Queries
    # ========================================================================
    
    def search_events(self, event_type: Optional[str] = None,
                     source: Optional[str] = None,
                     severity: Optional[str] = None,
                     limit: int = 1000) -> List[Event]:
        """Search events by type, source, severity."""
        q = self.session.query(Event)
        
        if event_type:
            q = q.filter(Event.event_type == event_type)
        if source:
            q = q.filter(Event.source == source)
        if severity:
            q = q.filter(Event.severity == severity)
        
        return q.order_by(Event.timestamp.desc()).limit(limit).all()
    
    def get_errors(self, hours: int = 24, limit: int = 100) -> List[Event]:
        """Get all errors from the last N hours."""
        cutoff = datetime.utcnow() - timedelta(hours=hours)
        
        return self.session.query(Event)\
            .filter(and_(Event.severity == 'ERROR', Event.timestamp >= cutoff))\
            .order_by(Event.timestamp.desc())\
            .limit(limit)\
            .all()
    
    # ========================================================================
    # Analytics & Metrics
    # ========================================================================
    
    def get_metrics_range(self, start_date: datetime, 
                         end_date: datetime) -> List[MetricsDaily]:
        """Get aggregated daily metrics for a date range."""
        return self.session.query(MetricsDaily)\
            .filter(and_(
                MetricsDaily.date >= start_date.date(),
                MetricsDaily.date <= end_date.date()
            ))\
            .order_by(MetricsDaily.date)\
            .all()
    
    def aggregate_metrics(self, run_id: str) -> Dict[str, Any]:
        """Compute metrics for a run and upsert into metrics_daily."""
        
        summary = self.get_run_summary(run_id)
        if 'error' in summary:
            return summary
        
        try:
            date_str = run_id.split('_')[1]  # '2026-09-25'
            run_date = datetime.strptime(date_str, '%Y-%m-%d').date()
        except (IndexError, ValueError):
            run_date = date.today()
        
        existing = self.session.query(MetricsDaily)\
            .filter(MetricsDaily.date == run_date)\
            .first()
        
        if existing:
            existing.papers_discovered += summary['papers_discovered']
            existing.papers_deduplicated += summary['papers_deduplicated']
            existing.papers_summarized += summary['summaries_generated']
            existing.errors_count += summary['errors']
            existing.warnings_count += summary['warnings']
            existing.run_success = summary['errors'] == 0
        else:
            existing = MetricsDaily(
                date=run_date,
                papers_discovered=summary['papers_discovered'],
                papers_deduplicated=summary['papers_deduplicated'],
                papers_summarized=summary['summaries_generated'],
                errors_count=summary['errors'],
                warnings_count=summary['warnings'],
                run_success=summary['errors'] == 0
            )
            self.session.add(existing)
        
        self.session.commit()
        return existing.to_dict()
