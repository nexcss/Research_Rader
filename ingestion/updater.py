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

        if arxiv_ids is None:
            papers = self.storage.get_papers_for_update_check()
            arxiv_ids = [p["arxiv_id"] for p in papers]

        batch_size = 20
        for i in range(0, len(arxiv_ids), batch_size):
            batch_ids = arxiv_ids[i:i + batch_size]

            try:
                results = self.arxiv_client.fetch_by_ids(batch_ids)
            except Exception as e:
                self.logger.error(f"Failed to fetch batch {batch_ids} from arXiv: {e}", exc_info=True)
                errors += len(batch_ids)
                continue

            import time
            time.sleep(3)

            for result in results:
                try:
                    if isinstance(result, dict):
                        arxiv_id = result["arxiv_id"]
                        new_version = result.get("version", 1)
                        title = result.get("title", "").strip()
                        authors = result.get("authors", "")
                        abstract = result.get("abstract", "").strip()
                        source_url = result.get("source_url", "")
                        updated_date = result.get("updated_date")
                        pdf_url = result.get("pdf_url") or f"https://arxiv.org/pdf/{arxiv_id}v{new_version}.pdf"
                    else:
                        entry_id = result.entry_id.split("/abs/")[-1]
                        arxiv_id = re.sub(r'v\d+$', '', entry_id)
                        version_part = result.entry_id.split("/")[-1]
                        new_version = 1
                        if "v" in version_part:
                            try:
                                new_version = int(version_part.split("v")[-1])
                            except ValueError:
                                new_version = 1
                        title = result.title.strip()
                        authors = ", ".join([a.name for a in result.authors])
                        abstract = result.summary.strip()
                        source_url = result.entry_id
                        updated_date = None
                        if getattr(result, "updated", None):
                            if isinstance(result.updated, str):
                                try:
                                    updated_date = datetime.fromisoformat(result.updated.replace("Z", "+00:00"))
                                except Exception:
                                    pass
                            else:
                                updated_date = result.updated
                        pdf_url = getattr(result, "pdf_url", None) or f"https://arxiv.org/pdf/{arxiv_id}v{new_version}.pdf"

                    stored = self.storage.get_paper_by_arxiv_id(arxiv_id)
                    checked += 1

                    if stored is None:
                        continue

                    current_version = stored.get("version", 1)
                    if new_version > current_version:
                        pdf_text = self.pdf_extractor.extract(pdf_url)

                        updated_paper = {
                            "arxiv_id": arxiv_id,
                            "title": title,
                            "authors": authors,
                            "abstract": abstract,
                            "source_url": source_url,
                            "published_date": stored.get("published_date"),
                            "updated_date": updated_date,
                            "version": new_version,
                            "citation_count": stored.get("citation_count", 0),
                            "is_archival": stored.get("is_archival", False),
                            "pdf_text": pdf_text,
                        }

                        self.storage.upsert_paper(updated_paper)

                        # Fix: summarize_paper takes 4 arguments (title, authors, abstract, pdf_text)
                        new_summary = self.summarizer.summarize_paper(
                            title=updated_paper["title"],
                            authors=updated_paper["authors"],
                            abstract=updated_paper["abstract"],
                            pdf_text=updated_paper["pdf_text"]
                        )
                        if new_summary:
                            updated_paper["summary"] = new_summary
                            self.storage.upsert_paper(updated_paper)

                        self.storage.log_run(
                            status="update",
                            papers_updated=1,
                            notes=f"Updated {arxiv_id} to v{new_version}",
                        )
                        updated += 1

                    self.storage.update_last_checked(arxiv_id)

                except Exception as e:
                    self.logger.error(f"Update check failed for arXiv paper {arxiv_id}: {e}", exc_info=True)
                    errors += 1
                    raise e # Do not swallow error silently as required

        return {"checked": checked, "updated": updated, "errors": errors}

    def citation_refresh(self, older_than_days: int = 30) -> int:
        papers = self.storage.get_papers_for_update_check(older_than_days)
        refreshed = 0

        for paper in papers:
            try:
                arxiv_id = paper["arxiv_id"]
                enrich_data = self.openalex_client.enrich(arxiv_id)
                new_citation_count = enrich_data.get("citation_count", 0)
                stored_count = paper.get("citation_count", 0)

                # Do not overwrite stored citation counts with 0 when OpenAlex fails
                if new_citation_count > 0 or stored_count == 0:
                    final_count = new_citation_count
                else:
                    final_count = stored_count

                if final_count != stored_count:
                    self.storage.upsert_paper(
                        {
                            **paper,
                            "citation_count": final_count,
                        }
                    )

                self.storage.update_last_checked(arxiv_id)
                refreshed += 1

            except Exception:
                continue

        return refreshed
