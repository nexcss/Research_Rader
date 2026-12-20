import pytest
from storage.manager import StorageManager

@pytest.fixture
def storage():
    import tempfile
    import os
    db_fd, db_path = tempfile.mkstemp(suffix=".db")
    os.close(db_fd)
    with tempfile.TemporaryDirectory() as chroma_dir:
        store = StorageManager(db_path=db_path, chroma_path=chroma_dir)
        yield store
    if os.path.exists(db_path):
        os.remove(db_path)

def test_status_hold_workflow(storage):
    paper_dict = {
        "arxiv_id": "test_123",
        "title": "Test Paper",
        "pdf_text": "raw text content"
    }
    storage.upsert_paper(paper_dict)
    
    storage.update_summary("test_123", "STATUS_HOLD")
    
    paper = storage.get_paper_by_arxiv_id("test_123")
    assert paper["summary"] == "STATUS_HOLD"
    assert paper["pdf_text"] == "raw text content"

    holds = storage.get_papers_with_status_hold()
    assert len(holds) == 1
    assert holds[0]["arxiv_id"] == "test_123"

def test_successful_summary_preserves_pdf_text(storage):
    paper_dict = {
        "arxiv_id": "test_456",
        "title": "Test Paper 2",
        "pdf_text": "raw text content"
    }
    storage.upsert_paper(paper_dict)
    
    storage.save_successful_summary("test_456", "Real summary")
    
    paper = storage.get_paper_by_arxiv_id("test_456")
    assert paper["summary"] == "Real summary"
    assert paper["pdf_text"] == "raw text content"
