# utils/event_bus.py
"""
Singleton event bus for emitting structured events throughout the pipeline.
"""

from storage.models import Event
from sqlalchemy.orm import Session
from datetime import datetime
from typing import Optional, Dict, Any
import logging

logger = logging.getLogger(__name__)


class EventBus:
    """
    Central event emitter. Initialize once at pipeline start, then use throughout.
    
    Usage:
        event_bus = EventBus(session)
        event_bus.set_run_id('run_2026-09-25_daily_ingest')
        
        # When discovering a paper:
        paper_id = 42
        correlation_id = f"arxiv_{arxiv_id}"
        event_bus.emit(
            event_type='paper_discovered',
            correlation_id=correlation_id,
            source='arxiv',
            paper_id=paper_id,
            metadata={'title': '...', 'authors': [...], 'url': '...'}
        )
    """
    
    def __init__(self, session: Session):
        self.session = session
        self.run_id = None
    
    def set_run_id(self, run_id: str):
        """Set the run ID for this pipeline execution."""
        self.run_id = run_id
        self.emit(
            event_type='run_started',
            correlation_id='system',
            source='scheduler',
            metadata={'run_id': run_id}
        )
    
    def emit(self, 
            event_type: str,
            correlation_id: str,
            source: str,
            paper_id: Optional[int] = None,
            metadata: Optional[Dict[str, Any]] = None,
            severity: str = 'INFO') -> Event:
        """
        Emit a structured event.
        
        Args:
            event_type: What happened (e.g., 'paper_discovered', 'paper_deduplicated')
            correlation_id: Unique ID to track this item through pipeline (e.g., 'arxiv_2409.12345')
            source: Where the event came from ('arxiv', 'dedup', 'summarization', etc.)
            paper_id: Optional database paper ID if applicable
            metadata: Event-specific data as dict (will be JSON serialized)
            severity: 'INFO', 'WARNING', 'ERROR'
        
        Returns:
            The created Event object
        """
        
        if not self.run_id:
            raise ValueError("run_id not set. Call set_run_id() first.")
        
        event = Event(
            run_id=self.run_id,
            correlation_id=correlation_id,
            event_type=event_type,
            timestamp=datetime.utcnow(),
            source=source,
            paper_id=paper_id,
            event_metadata=metadata or {},
            severity=severity
        )
        
        try:
            self.session.add(event)
            self.session.commit()
            logger.debug(f"Event emitted: {event_type} (correlation_id={correlation_id})")
        except Exception as e:
            logger.error(f"Failed to emit event {event_type}: {e}")
            self.session.rollback()
            raise
        
        return event


# Global singleton (initialize in main.py)
_event_bus = None

def get_event_bus() -> EventBus:
    """Get or create the global event bus."""
    global _event_bus
    if _event_bus is None:
        raise RuntimeError("EventBus not initialized. Call init_event_bus() first.")
    return _event_bus

def init_event_bus(session: Session) -> EventBus:
    """Initialize the global event bus."""
    global _event_bus
    _event_bus = EventBus(session)
    return _event_bus
