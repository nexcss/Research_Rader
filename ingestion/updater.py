import re


import yaml
from dotenv import load_dotenv

from ingestion.arxiv_client import ArxivClient
from ingestion.openalex_client import OpenAlexClient
from ingestion.pdf_extractor import PDFExtractor
from storage.manager import StorageManager

load_dotenv()


class UpdateChecker:
    def __init__(self, storage: StorageManager, summarizer, config_path="config.yaml"):
        self.storage = storage
        self.summarizer = summarizer

        # Load config
        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)

        from utils.logger import get_logger
        self.logger = get_logger("ingestion.updater")
        self.arxiv_client = ArxivClient()
        self.pdf_extractor = PDFExtractor()
        self.openalex_client = OpenAlexClient()

    def check_for_updates(self, arxiv_ids: list[str] = None) -> dict:
        checked = 0
        updated = 0
        errors = 0

        # Get arxiv_ids if not provided
        if arxiv_ids is None:
            papers = self.storage.get_papers_for_update_check()
            arxiv_ids = [p["arxiv_id"] for p in papers]

        # Process in batches of 20
        batch_size = 20
        for i in range(0, len(arxiv_ids), batch_size):
            batch_ids = arxiv_ids[i:i + batch_size]

            try:
                import arxiv

                search = arxiv.Search(id_list=batch_ids)
                results = list(search.results())
            except Exception:
                errors += 1
                continue

            # Sleep 3 seconds after each batch
            import time

            time.sleep(3)

            for result in results:
                try:
                    # Parse arxiv_id (bare, no version)
                    entry_id = result.entry_id.split("/abs/")[-1]
                    arxiv_id = re.sub(r'v\d+$', '', entry_id)

                    # Parse new_version
                    version_part = result.entry_id.split("/")[-1]
                    new_version = 1
                    if "v" in version_part:
                        try:
                            new_version = int(version_part.split("v")[-1])
                        except ValueError:
                            new_version = 1

                    stored = self.storage.get_paper_by_arxiv_id(arxiv_id)
                    checked += 1

                    if stored is None:
                        continue

                    # Check if version has increased
                    current_version = stored.get("version", 1)
                    if new_version > current_version:
                        # Re-extract PDF text using valid PDF URL
                        pdf_url = getattr(result, "pdf_url", None) or f"https://arxiv.org/pdf/{arxiv_id}v{new_version}.pdf"
                        pdf_text = self.pdf_extractor.extract(pdf_url)

                        # Build updated paper dict
                        updated_paper = {
                            "arxiv_id": arxiv_id,
                            "title": result.title.strip(),
                            "authors": ", ".join([a.name for a in result.authors]),
                            "abstract": result.summary.strip(),
                            "source_url": result.entry_id,
                            "published_date": stored.get("published_date"),
                            "updated_date": result.updated,
                            "version": new_version,
                            "citation_count": stored.get("citation_count", 0),
                            "is_archival": stored.get("is_archival", False),
                            "pdf_text": pdf_text,
                        }

                        # Upsert with updated version
                        self.storage.upsert_paper(updated_paper)

                        # Force re-summarization by setting summary to None
                        new_summary = self.summarizer.summarize_paper(
                            {**updated_paper, "summary": None}
                        )
                        if new_summary:
                            updated_paper["summary"] = new_summary
                            self.storage.upsert_paper(updated_paper)

                        # Log the update
                        self.storage.log_run(
                            status="update",
                            papers_updated=1,
                            notes=f"Updated {arxiv_id} to v{new_version}",
                        )
                        updated += 1

                    # Update last_checked regardless of version change
                    self.storage.update_last_checked(arxiv_id)

                except Exception as e:
                    self.logger.error(f"Update check failed for arXiv paper {arxiv_id}: {e}", exc_info=True)
                    errors += 1
                    continue

        return {"checked": checked, "updated": updated, "errors": errors}

    def citation_refresh(self, older_than_days: int = 30) -> int:
        papers = self.storage.get_papers_for_update_check(older_than_days)
        refreshed = 0

        for paper in papers:
            try:
                arxiv_id = paper["arxiv_id"]

                # Get new citation count
                enrich_data = self.openalex_client.enrich(arxiv_id)
                new_citation_count = enrich_data.get("citation_count", 0)
                stored_count = paper.get("citation_count", 0)

                # Only update if count changed
                if new_citation_count != stored_count:
                    self.storage.upsert_paper(
                        {
                            **paper,
                            "citation_count": new_citation_count,
                        }
                    )

                # Update last_checked
                self.storage.update_last_checked(arxiv_id)
                refreshed += 1

            except Exception:
                continue

        return refreshed
