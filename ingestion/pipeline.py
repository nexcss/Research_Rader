import argparse
import sys
import yaml
import uuid
from pathlib import Path

from storage.manager import StorageManager
from ingestion.arxiv_client import ArxivClient
from ingestion.semantic_scholar_client import SemanticScholarClient
from ingestion.pdf_extractor import PDFExtractor
from ingestion.dedup import DeduplicationEngine
from utils.logger import get_logger
import signal

logger = get_logger("ingestion.pipeline")

_shutdown_requested = False
def _handle_signal(sig, frame):
    global _shutdown_requested
    _shutdown_requested = True
    logger.info(f"Shutdown signal {sig} received. Finishing current paper then exiting.")

try:
    signal.signal(signal.SIGTERM, _handle_signal)
    signal.signal(signal.SIGINT, _handle_signal)
except ValueError:
    pass


class IngestionPipeline:
    def __init__(self, config_path=None):
        self.logger = get_logger("ingestion.pipeline")
        if config_path is None:
            config_path = Path(__file__).parent.parent / "config.yaml"
        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)

        self.storage = StorageManager()
        self.arxiv_client = ArxivClient()
        self.s2_client = SemanticScholarClient()
        self.pdf_extractor = PDFExtractor()
        self.dedup = DeduplicationEngine(self.storage)

    def run(self, queries: list[str] = None, max_results: int = None, since_days: int = None, run_type: str = "NORMAL", query_text: str = None, run_id: str = None):
        if not run_id:
            run_id = str(uuid.uuid4())

        self.logger.info(f"Starting ingestion pipeline run ({run_type}). Run ID: {run_id}")
        if run_type == "TOPIC" and query_text:
            queries = [query_text]
        elif queries is None:
            queries = self.config["queries"]

        if max_results is None:
            max_results = self.config["pipeline"]["max_results_per_query"]

        found = 0
        inserted = 0
        skipped = 0
        rejected = 0

        for query in queries:
            self.logger.info(f"Searching for '{query}' on arXiv.")
            papers = self.arxiv_client.search(query, max_results=max_results)
            found += len(papers)

            for paper in papers:
                try:
                    s2_data = self.s2_client.enrich(paper['title'])
                    if s2_data:
                        paper['citation_count'] = s2_data.get('citationCount', 0)
                    else:
                        paper['citation_count'] = 0
                    
                    paper["pdf_text"] = self.pdf_extractor.extract(paper["pdf_url"])
                    paper["created_run_id"] = run_id

                    decision, reason = self.dedup.check(paper)
                    if decision == "reject":
                        self.logger.debug(f"Paper {paper['arxiv_id']} rejected: {reason}")
                        rejected += 1
                        continue
                    
                    paper.setdefault('summary', None)
                    paper.setdefault('is_archival', False)

                    was_inserted = self.storage.upsert_paper(paper)
                    if was_inserted:
                        self.logger.info(f"Inserted new paper {paper['arxiv_id']}.")
                        inserted += 1
                    else:
                        self.logger.info(f"Updated existing paper {paper['arxiv_id']}.")
                        skipped += 1

                except Exception as e:
                    self.logger.error(
                        f"Failed to process paper {paper.get('arxiv_id')}: {e}",
                        exc_info=True)
                    continue
        
        self.logger.info(f"Pipeline run finished. Found: {found}, Inserted: {inserted}, Skipped/Updated: {skipped}, Rejected: {rejected}")
        self.storage.log_run(
            status="Completed",
            papers_found=found,
            papers_inserted=inserted,
            papers_updated=skipped,
            papers_skipped=skipped,
            papers_rejected=rejected,
            notes=f"Run type: {run_type}, query: {query_text or ', '.join(queries)}",
            run_type=run_type,
            query_text=query_text or ", ".join(queries),
            run_id=run_id
        )
        return {"found": found, "inserted": inserted, "skipped": skipped, "rejected": rejected, "run_id": run_id}
