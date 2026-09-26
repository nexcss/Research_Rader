# tests/test_event_emission.py

import pytest
from utils.event_bus import EventBus, init_event_bus
from storage.manager import StorageManager
from storage.log_manager import LogManager
from storage.models import Event, AuditLog, Paper
from datetime import datetime

def test_event_emission():
    """Test that events are created correctly."""
    storage = StorageManager()
    session = storage.get_session()
    
    event_bus = EventBus(session)
    event_bus.set_run_id('test_run_001')
    
    # Emit a test event
    event = event_bus.emit(
        event_type='test_event',
        correlation_id='test_correlation_123',
        source='test',
        paper_id=None,
        metadata={'test': True}
    )
    
    # Verify it was stored
    stored = session.query(Event).filter(Event.id == event.id).first()
    assert stored is not None
    assert stored.event_type == 'test_event'
    assert stored.correlation_id == 'test_correlation_123'
    session.close()

def test_event_search():
    """Test querying events."""
    storage = StorageManager()
    session = storage.get_session()
    log_mgr = LogManager(session)
    
    # Insert test event
    event_bus = EventBus(session)
    event_bus.set_run_id('search_test_run')
    
    event_bus.emit(
        event_type='paper_discovered',
        correlation_id='test_paper_1',
        source='arxiv',
        metadata={'title': 'Test Paper'}
    )
    
    # Search for it
    results = log_mgr.search_events(event_type='paper_discovered', source='arxiv')
    assert len(results) > 0
    assert results[0].event_type == 'paper_discovered'
    session.close()

def test_audit_log_triggers():
    """Test audit log capturing paper insert/update."""
    storage = StorageManager()
    session = storage.get_session()
    log_mgr = LogManager(session)
    
    arxiv_id = f"test_arxiv_{datetime.utcnow().timestamp()}"
    paper = Paper(
        arxiv_id=arxiv_id,
        title="Trigger Test Paper",
        authors="Test Author",
        created_run_id="test_run_audit"
    )
    session.add(paper)
    session.commit()
    
    # Check paper trace
    trace = log_mgr.trace_paper(paper.id)
    assert trace['paper_id'] == paper.id
    assert len(trace['audit_changes']) > 0
    assert trace['audit_changes'][0]['change_type'] == 'INSERT'
    session.close()
