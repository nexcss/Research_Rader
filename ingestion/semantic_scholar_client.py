import os
import requests
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from utils.logger import get_logger
from dotenv import load_dotenv

load_dotenv()

class SemanticScholarClient:
    def __init__(self):
        self.logger = get_logger("ingestion.s2")
        self.api_key = os.getenv("SEMANTIC_SCHOLAR_API_KEY")
        self.base_url = "https://api.semanticscholar.org/graph/v1"

    def enrich(self, title: str) -> dict | None:
        try:
            return self._enrich_with_retry(title)
        except Exception as e:
            self.logger.warning(
                f"Semantic Scholar unavailable for '{title}': {e}. "
                f"Continuing with arXiv-only data.")
            return None

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=4, max=30),
        retry=retry_if_exception_type(requests.exceptions.RequestException)
    )
    def _enrich_with_retry(self, title: str) -> dict | None:
        headers = {"x-api-key": self.api_key}
        params = {
            "query": title,
            "fields": "citationCount,tldr",
            "limit": 1
        }
        
        # The actual request is inside this function, which is decorated with @retry
        response = requests.get(f"{self.base_url}/paper/search", headers=headers, params=params, timeout=30)
        response.raise_for_status()
        
        data = response.json()
        if data.get("total", 0) > 0:
            return data["data"][0]
        return None
