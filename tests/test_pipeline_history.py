import pytest
from storage.manager import StorageManager

def test_create_and_update_run_log():
    storage = StorageManager()
    storage.cleanup_orphaned_runs()
    
    # Create log
    log_id = storage.create_run_log(status="RUNNING", notes="Test run started")
    assert log_id > 0
    assert storage.is_pipeline_running() is True
    
    # Update log
    success = storage.update_run_log(
        log_id=log_id,
        status="COMPLETED",
        papers_found=10,
        papers_inserted=5,
        papers_skipped=5,
        notes="Test run completed"
    )
    assert success is True
    assert storage.is_pipeline_running() is False
    
    # Verify in history
    logs = storage.get_all_run_logs(limit=10)
    found_log = next((l for l in logs if l["id"] == log_id), None)
    assert found_log is not None
    assert found_log["status"] == "COMPLETED"
    assert found_log["papers_found"] == 10
    assert found_log["papers_inserted"] == 5

def test_cleanup_orphaned_runs():
    storage = StorageManager()
    log_id = storage.create_run_log(status="Running Ingestion Pipeline...", notes="Orphaned test")
    assert storage.is_pipeline_running() is True
    
    count = storage.cleanup_orphaned_runs()
    assert count >= 1
    assert storage.is_pipeline_running() is False
    
    logs = storage.get_all_run_logs(limit=10)
    found_log = next((l for l in logs if l["id"] == log_id), None)
    assert found_log is not None
    assert "FAILED" in found_log["status"]

def test_api_concurrency():
    from fastapi.testclient import TestClient
    from api.server import app, storage
    
    client = TestClient(app)
    storage.cleanup_orphaned_runs()
    
    # Create active run
    log_id = storage.create_run_log(status="Running Ingestion Pipeline...")
    
    # Attempting to trigger run while running should return 409
    res = client.post("/api/pipeline/run")
    assert res.status_code == 409
    assert res.json()["status"] == "REJECTED"
    
    # Attempting to trigger repair while running should return 409
    res2 = client.post("/api/pipeline/repair")
    assert res2.status_code == 409
    assert res2.json()["status"] == "REJECTED"
    
    # Cleanup log
    storage.update_run_log(log_id, status="Completed")

