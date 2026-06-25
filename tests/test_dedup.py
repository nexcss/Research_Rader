from datetime import datetime, timedelta, timezone
from unittest.mock import Mock, patch

import pytest

from ingestion.dedup import DeduplicationEngine


@pytest.fixture
def valid_paper():
    """Return a valid paper dict."""
    return {
        "arxiv_id": "2312.04567",
        "title": "Test Paper Title",
        "authors": "John Doe, Jane Smith",
        "abstract": "This is a test abstract.",
        "source_url": "https://arxiv.org/abs/2312.04567v1",
        "published_date": datetime.now(timezone.utc) - timedelta(days=30),
        "updated_date": datetime.now(timezone.utc) - timedelta(days=30),
        "version": 1,
        "citation_count": 0,
        "is_archival": False,
        "pdf_text": "",
    }


class TestDeduplicationEngine:
    def test_exact_duplicate(self, valid_paper):
        """Test rejection of exact duplicate papers."""
        mock_storage = Mock()
        mock_storage.paper_exists.return_value = True

        dedup = DeduplicationEngine(mock_storage, similarity_threshold=0.92, archival_age_years=2)

        decision, reason = dedup.check(valid_paper)

        assert decision == "reject"
        assert reason == "exact_duplicate"
        mock_storage.paper_exists.assert_called_once_with("2312.04567")

    def test_invalid_source(self, valid_paper):
        """Test rejection of papers with invalid source URLs."""
        mock_storage = Mock()
        mock_storage.paper_exists.return_value = False

        valid_paper["source_url"] = "https://random-blog.com/paper"

        dedup = DeduplicationEngine(mock_storage, similarity_threshold=0.92, archival_age_years=2)

        decision, reason = dedup.check(valid_paper)

        assert decision == "reject"
        assert reason == "invalid_source"

    def test_archival_paper(self, valid_paper):
        """Test archival status for papers older than archival_age_years."""
        mock_storage = Mock()
        mock_storage.paper_exists.return_value = False
        mock_storage.search_similar.return_value = []

        # Set published_date to 3 years ago
        valid_paper["published_date"] = datetime.now(timezone.utc) - timedelta(days=3 * 365)

        dedup = DeduplicationEngine(mock_storage, similarity_threshold=0.92, archival_age_years=2)

        decision, reason = dedup.check(valid_paper)

        assert decision == "archival"
        assert reason == "old_paper"
        assert valid_paper["is_archival"] is True

    def test_new_paper_accepted(self, valid_paper):
        """Test acceptance of new papers with low semantic similarity."""
        mock_storage = Mock()
        mock_storage.paper_exists.return_value = False
        # Return result with distance 0.5 (similarity = 0.5 < 0.92 threshold)
        mock_storage.search_similar.return_value = [{"distance": 0.5}]

        dedup = DeduplicationEngine(mock_storage, similarity_threshold=0.92, archival_age_years=2)

        decision, reason = dedup.check(valid_paper)

        assert decision == "accept"
        assert reason == "new_paper"
        mock_storage.search_similar.assert_called_once()
