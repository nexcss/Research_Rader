import pytest
from unittest.mock import MagicMock
from ingestion.updater import UpdateChecker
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

def test_updater_summarize_paper_four_arguments(storage):
    # Setup paper in storage with version 1
    storage.upsert_paper({
        "arxiv_id": "2401.00001",
        "title": "Old Title",
        "authors": "Author A",
        "abstract": "Old abstract",
        "version": 1,
        "pdf_text": "old text"
    })

    summarizer = MagicMock()
    summarizer.summarize_paper.return_value = "Updated Summary Content"

    checker = UpdateChecker(storage=storage, summarizer=summarizer, config_path="config.yaml")
    checker.arxiv_client = MagicMock()
    
    # Mock arXiv client to return a newer version
    from datetime import datetime, timezone
    mock_result = MagicMock()
    mock_result.entry_id = "http://arxiv.org/abs/2401.00001v2"
    mock_result.title = "New Title"
    mock_result.summary = "New abstract"
    mock_result.updated = datetime.now(timezone.utc)
    mock_author = MagicMock()
    mock_author.name = "Author B"
    mock_result.authors = [mock_author]
    checker.arxiv_client.fetch_by_ids.return_value = [mock_result]
    checker.pdf_extractor = MagicMock()
    checker.pdf_extractor.extract.return_value = "new pdf text"

    res = checker.check_for_updates(["2401.00001"])
    assert res["updated"] == 1

    # Verify summarize_paper was called with 4 keyword arguments: title, authors, abstract, pdf_text
    summarizer.summarize_paper.assert_called_once()
    _, kwargs = summarizer.summarize_paper.call_args
    assert "title" in kwargs
    assert "authors" in kwargs
    assert "abstract" in kwargs
    assert "pdf_text" in kwargs

def test_citation_refresh_preservation_on_openalex_failure(storage):
    # Setup paper with an existing citation count
    storage.upsert_paper({
        "arxiv_id": "2401.00002",
        "title": "Cited Paper",
        "citation_count": 15
    })

    summarizer = MagicMock()
    checker = UpdateChecker(storage=storage, summarizer=summarizer, config_path="config.yaml")
    
    # Mock openalex_client to return citation_count = 0 (failure/not found)
    checker.openalex_client = MagicMock()
    checker.openalex_client.enrich.return_value = {"citation_count": 0}

    refreshed = checker.citation_refresh(older_than_days=0)
    assert refreshed == 1

    # Verify citation count was preserved (not overwritten with 0)
    paper = storage.get_paper_by_arxiv_id("2401.00002")
    assert paper["citation_count"] == 15
