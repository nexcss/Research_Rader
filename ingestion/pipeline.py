import argparse
import sys
import yaml
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from storage.manager import StorageManager
from ingestion.arxiv_client import ArxivClient
from ingestion.openalex_client import OpenAlexClient
from ingestion.pdf_extractor import PDFExtractor
from ingestion.dedup import DeduplicationEngine


class IngestionPipeline:
    def __init__(self, config_path="config.yaml"):
        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)

        self.storage = StorageManager()
        self.arxiv_client = ArxivClient()
        self.openalex_client = OpenAlexClient()
        self.pdf_extractor = PDFExtractor(
            max_pages=self.config["pipeline"]["pdf_max_pages"],
            max_chars=self.config["pipeline"]["pdf_max_chars"],
        )
        self.dedup = DeduplicationEngine(
            self.storage,
            similarity_threshold=self.config["deduplication"]["semantic_similarity_threshold"],
            archival_age_years=self.config["deduplication"]["archival_age_years"],
        )

    def run(self, queries: list[str] = None, max_results: int = None, since_days: int = None) -> dict:
        if queries is None:
            queries = self.config["queries"]
        if max_results is None:
            max_results = self.config["pipeline"]["max_results_per_query"]
        if since_days is None:
            since_days = self.config["pipeline"]["since_days"]

        found = 0
        inserted = 0
        skipped = 0
        rejected = 0

        for query in queries:
            papers = self.arxiv_client.search(query, max_results, since_days)
            found += len(papers)

            for paper in papers:
                enrich_data = self.openalex_client.enrich(paper["arxiv_id"])
                paper["citation_count"] = enrich_data["citation_count"]
                paper["pdf_text"] = self.pdf_extractor.extract(paper["arxiv_id"])

                decision, reason = self.dedup.check(paper)
                if decision == "reject":
                    rejected += 1
                    continue

                was_inserted = self.storage.upsert_paper(paper)
                if decision == "accept":
                    inserted += 1
                else:  # archival
                    if was_inserted:
                        inserted += 1
                    else:
                        skipped += 1

        self.storage.log_run(
            status="success",
            papers_found=found,
            papers_inserted=inserted,
            papers_skipped=skipped,
        )
        return {"found": found, "inserted": inserted, "skipped": skipped, "rejected": rejected}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run ingestion pipeline")
    parser.add_argument("--query", type=str, help="Query to search for")
    parser.add_argument("--max", type=int, help="Maximum results per query")
    args = parser.parse_args()

    pipeline = IngestionPipeline()
    results = pipeline.run(
        queries=[args.query] if args.query else None,
        max_results=args.max,
    )
    print(f"Papers found: {results['found']}")
    print(f"Papers inserted: {results['inserted']}")
    print(f"Papers skipped (updated): {results['skipped']}")
    print(f"Papers rejected: {results['rejected']}")
