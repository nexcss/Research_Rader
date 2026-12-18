import yaml
import re
import logging
from urllib.parse import urlparse
from datetime import datetime, timezone
from utils.logger import get_logger

def sanitise_question(raw: str) -> str:
    if not raw:
        return ""
    cleaned = raw.strip()[:500]
    cleaned = re.sub(r'[&<>{}\[\]`]', '', cleaned)
    cleaned = re.sub(r'\s+', ' ', cleaned)
    return cleaned

class DeduplicationEngine:
    ALLOWED_DOMAINS = {"arxiv.org", "semanticscholar.org", "ar5iv.labs.arxiv.org"}

    def __init__(self, storage_manager):
        self.storage = storage_manager
        self.logger = get_logger("ingestion.dedup", level=logging.DEBUG)
        
        with open("config.yaml") as f:
            cfg = yaml.safe_load(f)
        self.threshold = cfg["deduplication"]["semantic_similarity_threshold"]
        self.archival_age_years = cfg["deduplication"]["archival_age_years"]

    def _validate_source(self, url: str) -> bool:
        if not url:
            return False
        try:
            domain = urlparse(url).netloc.lower()
            domain = domain.replace("www.", "")
            return domain in self.ALLOWED_DOMAINS
        except Exception:
            return False

    def _emit_event(self, paper: dict, decision: str, reason: str, extra: dict = None):
        try:
            from utils.event_bus import get_event_bus
            event_bus = get_event_bus()
            if event_bus and decision == "reject":
                meta = {'reason': reason, 'title': paper.get('title')}
                if extra:
                    meta.update(extra)
                event_bus.emit(
                    event_type='paper_deduplicated',
                    correlation_id=f"arxiv_{paper.get('arxiv_id', '')}",
                    source='deduplication',
                    paper_id=None,
                    metadata=meta,
                    severity='INFO' if reason == 'exact_duplicate' else 'WARNING'
                )
        except Exception:
            pass

    def check(self, paper: dict) -> tuple[str, str]:
        """Check paper for duplicates and return (decision, reason)."""

        # CHECK 1 - Exact match
        if self.storage.paper_exists(paper["arxiv_id"]):
            self.logger.debug(f"Paper {paper['arxiv_id']} rejected: exact duplicate.")
            self._emit_event(paper, "reject", "exact_duplicate")
            return ("reject", "exact_duplicate")

        # CHECK 2 - Source validation
        if not self._validate_source(paper.get("source_url", "")):
            self.logger.debug(f"Paper {paper['arxiv_id']} rejected: invalid source.")
            self._emit_event(paper, "reject", "invalid_source")
            return ("reject", "invalid_source")

        # CHECK 3 - Semantic similarity
        results = self.storage.search_similar(
            paper["title"] + " " + paper.get("abstract", ""), n_results=3
        )
        if results:
            for res in results:
                dist = res.get("distance")
                if dist is not None and dist < (1 - self.threshold):
                    self.logger.info(
                        f"Semantic duplicate detected (dist={dist:.4f}, "
                        f"threshold={1-self.threshold:.4f}): {paper['title'][:60]}")
                    self._emit_event(paper, "reject", "semantic_duplicate", {'similarity_score': 1 - dist if dist is not None else None})
                    return ("reject", "semantic_duplicate")

        # CHECK 4 - Freshness check
        pub_date = paper.get("published_date")
        if pub_date:
            try:
                if isinstance(pub_date, str):
                    pub_date = datetime.fromisoformat(pub_date.replace('Z', '+00:00'))
                age_years = (datetime.now(timezone.utc) - pub_date).days / 365.0
                if age_years > self.archival_age_years:
                    paper["is_archival"] = True
                    self.logger.debug(f"Paper {paper['arxiv_id']} is archival.")
                    return ("archival", "old_paper")
            except (ValueError, TypeError):
                self.logger.warning(f"Could not parse published_date '{pub_date}' for paper {paper['arxiv_id']}.")

        # All checks passed
        self.logger.debug(f"Paper {paper['arxiv_id']} accepted.")
        return ("accept", "new_paper")
