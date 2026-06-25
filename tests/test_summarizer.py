from unittest.mock import Mock, patch

import pytest

from agent.summarizer import SummarizationAgent


@pytest.fixture
def mock_storage():
    storage = Mock()
    return storage


@pytest.fixture
def fake_paper():
    return {
        "title": "Test Paper",
        "abstract": "This is a test abstract.",
        "pdf_text": "This is the PDF text content.",
    }


@patch("agent.summarizer.Client")
@patch("agent.summarizer.load_dotenv")
def test_summarize_paper_returns_string(mock_load_dotenv, mock_client_class, fake_paper, mock_storage):
    # Mock the client and its chat method
    mock_client = Mock()
    mock_client_class.return_value = mock_client
    mock_client.chat.return_value = {
        "message": {"content": "**Problem:** X\n**Method:** Y\n**Results:** Z\n**Significance:** W"}
    }

    agent = SummarizationAgent(mock_storage)
    result = agent.summarize_paper(fake_paper)

    # Assert return value is a non-empty string containing the expected sections
    assert isinstance(result, str)
    assert len(result) > 0
    assert "Problem:" in result
    assert "Method:" in result
    assert "Results:" in result
    assert "Significance:" in result

    # Verify client.chat was called
    mock_client.chat.assert_called_once()
    call_args = mock_client.chat.call_args
    assert call_args[1]["model"] == "batiai/gemma4-e2b:q4"
    assert "content" in call_args[1]["messages"][0]


@patch("agent.summarizer.Client")
@patch("agent.summarizer.load_dotenv")
def test_explain_paper_missing_info(mock_load_dotenv, mock_client_class, mock_storage):
    # Mock the client and its chat method to return "not available" response
    mock_client = Mock()
    mock_client_class.return_value = mock_client
    mock_client.chat.return_value = {
        "message": {"content": "This information is not available in the stored paper content."}
    }

    agent = SummarizationAgent(mock_storage)
    paper = {
        "title": "Test Paper",
        "abstract": "Test abstract.",
        "summary": "Test summary.",
        "pdf_text": "Test PDF text.",
    }
    result = agent.explain_paper(paper, "What is the main contribution?")

    # Assert return value contains "not available"
    assert "not available" in result

    # Verify client.chat was called
    mock_client.chat.assert_called_once()


@patch("agent.summarizer.Client")
@patch("agent.summarizer.load_dotenv")
def test_summarize_paper_already_summarized(mock_load_dotenv, mock_client_class, mock_storage):
    # Test that if paper already has a summary, it's returned directly
    mock_client = Mock()
    mock_client_class.return_value = mock_client

    agent = SummarizationAgent(mock_storage)
    paper = {
        "title": "Test Paper",
        "abstract": "Test abstract.",
        "summary": "Existing summary.",
    }
    result = agent.summarize_paper(paper)

    # Should return existing summary without calling API
    assert result == "Existing summary."
    mock_client.chat.assert_not_called()


@patch("agent.summarizer.Client")
@patch("agent.summarizer.load_dotenv")
def test_summarize_paper_error_handling(mock_load_dotenv, mock_client_class, fake_paper, mock_storage):
    # Test that on exception, empty string is returned
    mock_client = Mock()
    mock_client_class.return_value = mock_client
    mock_client.chat.side_effect = Exception("API Error")

    agent = SummarizationAgent(mock_storage)
    result = agent.summarize_paper(fake_paper)

    assert result == ""
