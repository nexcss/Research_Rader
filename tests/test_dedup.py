import pytest
from unittest.mock import Mock
from datetime import datetime, timedelta, timezone

from ingestion.dedup import DeduplicationEngine, sanitise_question

@pytest.fixture
def mock_storage():
    return Mock()

@pytest.fixture
def dedup_engine(mock_storage):
    # Preserve original config.yaml
    original_content = None
    try:
        with open("config.yaml", "r") as f:
            original_content = f.read()
    except Exception:
        pass

    try:
        with open("config.yaml", "w") as f:
            f.write("""queries:
  - "deep learning"
  - "machine learning"

pipeline:
  max_results_per_query: 5
  since_days: 7
  pdf_max_pages: 2
  pdf_max_chars: 3000

deduplication:
  semantic_similarity_threshold: 0.97
  archival_age_years: 2
""")
        yield DeduplicationEngine(mock_storage)
    finally:
        if original_content is not None:
            with open("config.yaml", "w") as f:
                f.write(original_content)

@pytest.fixture
def base_paper():
    return {
        "arxiv_id": "2401.00001",
        "title": "A survey of Large Language Models",
        "abstract": "This paper reviews the recent advances in large language models...",
        "source_url": "https://arxiv.org/abs/2401.00001v1",
        "published_date": datetime.now(timezone.utc).isoformat()
    }

def test_exact_duplicate_rejected(dedup_engine, mock_storage, base_paper):
    mock_storage.paper_exists.return_value = True
    decision, reason = dedup_engine.check(base_paper)
    assert decision == "reject"
    assert reason == "exact_duplicate"

def test_semantic_near_duplicate_at_097_rejected(dedup_engine, mock_storage, base_paper):
    mock_storage.paper_exists.return_value = False
    # ChromaDB cosine distance is 1 - similarity. So similarity of 0.975 is distance of 0.025
    # This is less than (1 - 0.97) = 0.03
    mock_storage.search_similar.return_value = [{"distance": 0.025}]
    decision, reason = dedup_engine.check(base_paper)
    assert decision == "reject"
    assert reason == "semantic_duplicate"

def test_two_different_rlhf_papers_both_accepted(dedup_engine, mock_storage):
    mock_storage.paper_exists.return_value = False
    
    paper1 = {
        "arxiv_id": "2401.00002",
        "title": "Training with RLHF",
        "abstract": "We use RLHF to train our model...",
        "source_url": "https://arxiv.org/abs/2401.00002v1",
        "published_date": datetime.now(timezone.utc).isoformat()
    }
    
    paper2 = {
        "arxiv_id": "2401.00003",
        "title": "RLHF for Safety",
        "abstract": "A different approach to RLHF for safety alignment...",
        "source_url": "https://arxiv.org/abs/2401.00003v1",
        "published_date": datetime.now(timezone.utc).isoformat()
    }
    
    # Simulate that paper1 is already in the DB, and its distance to paper2 is > 0.03
    mock_storage.search_similar.return_value = [{"distance": 0.1}]
    decision, reason = dedup_engine.check(paper2)
    assert decision == "accept"
    assert reason == "new_paper"

def test_invalid_source_url_rejected(dedup_engine, mock_storage, base_paper):
    mock_storage.paper_exists.return_value = False
    base_paper["source_url"] = "http://my-cool-blog.com/llms-are-neat"
    decision, reason = dedup_engine.check(base_paper)
    assert decision == "reject"
    assert reason == "invalid_source"

def test_old_paper_flagged_archival_not_dropped(dedup_engine, mock_storage, base_paper):
    mock_storage.paper_exists.return_value = False
    mock_storage.search_similar.return_value = [] # no semantic duplicates
    
    three_years_ago = datetime.now(timezone.utc) - timedelta(days=3*365)
    base_paper["published_date"] = three_years_ago.isoformat()

    decision, reason = dedup_engine.check(base_paper)
    assert decision == "archival"
    assert reason == "old_paper"
    assert base_paper["is_archival"] is True

def test_sanitise_strips_injection_characters():
    dirty_string = "<script>alert('xss')</script> `rm -rf /`"
    clean_string = sanitise_question(dirty_string)
    assert "<" not in clean_string
    assert ">" not in clean_string
    assert "`" not in clean_string
    assert "script" in clean_string # content should be preserved
    assert len(clean_string.split()) < 6 # check for space normalization
