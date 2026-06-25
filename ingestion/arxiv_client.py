import time

import arxiv


class ArxivClient:
    def search(self, query: str, max_results: int = 30, since_days: int = 7) -> list[dict]:
        import datetime

        client = arxiv.Client()
        search = arxiv.Search(
            query=query,
            max_results=max_results,
            sort_by=arxiv.SortCriterion.SubmittedDate,
        )

        results = []
        cutoff_date = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=since_days)

        for result in client.results(search):
            # Check if published date is within since_days
            if result.published and result.published >= cutoff_date:
                # Extract arxiv_id from entry_id
                entry_id = result.entry_id.split("/abs/")[-1]
                # Strip version suffix
                arxiv_id = entry_id.rstrip("v0123456789")

                # Parse version number from entry_id
                version = 1
                if "v" in entry_id:
                    try:
                        version = int(entry_id.split("v")[-1])
                    except ValueError:
                        version = 1

                paper_dict = {
                    "arxiv_id": arxiv_id,
                    "title": result.title.strip(),
                    "authors": ", ".join([a.name for a in result.authors]),
                    "abstract": result.summary.strip(),
                    "source_url": result.entry_id,
                    "published_date": result.published,
                    "updated_date": result.updated,
                    "version": version,
                    "citation_count": 0,
                    "is_archival": False,
                    "pdf_text": "",
                }
                results.append(paper_dict)
                time.sleep(3)  # Respect arXiv ToS

        return results
