import time

import requests


class OpenAlexClient:
    def __init__(self):
        self.base_url = "https://api.openalex.org"
        self.headers = {
            "User-Agent": "ResearchRadar/1.0 (mailto:researchradar@example.com)"
        }

    def enrich(self, arxiv_id: str) -> dict:
        url = f"{self.base_url}/works/https://arxiv.org/abs/{arxiv_id}"
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            time.sleep(1)  # Polite crawling

            if response.status_code == 200:
                data = response.json()
                return {"citation_count": data.get("cited_by_count", 0)}
            else:
                return {"citation_count": 0}
        except Exception:
            return {"citation_count": 0}
