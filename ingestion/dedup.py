from datetime import datetime, timezone


class DeduplicationEngine:
    def __init__(
        self,
        storage,
        similarity_threshold: float = 0.92,
        archival_age_years: int = 2,
    ):
        self.storage = storage
        self.similarity_threshold = similarity_threshold
        self.archival_age_years = archival_age_years

    def check(self, paper: dict) -> tuple[str, str]:
        """Check paper for duplicates and return (decision, reason)."""

        # CHECK 1 - Exact match
        if self.storage.paper_exists(paper["arxiv_id"]):
            return ("reject", "exact_duplicate")

        # CHECK 2 - Source validation
        url = paper.get("source_url", "")
        if not url.startswith("https://arxiv.org"):
            return ("reject", "invalid_source")

        # CHECK 3 - Freshness check
        pub_date = paper.get("published_date")
        if pub_date is not None:
            age_years = (datetime.now(timezone.utc) - pub_date).days / 365.0
            if age_years > self.archival_age_years:
                paper["is_archival"] = True
                return ("archival", "old_paper")

        # CHECK 4 - Semantic similarity
        results = self.storage.search_similar(
            paper["title"] + " " + paper["abstract"], n_results=3
        )
        for result in results:
            distance = result.get("distance")
            if distance is not None:
                similarity = 1 - distance
                if similarity > self.similarity_threshold:
                    return ("reject", "semantic_duplicate")

        # All checks passed
        return ("accept", "new_paper")
