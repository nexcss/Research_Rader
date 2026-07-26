import os
import time
from datetime import datetime

import yaml
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from dotenv import load_dotenv

from agent.summarizer import SummarizationAgent
from ingestion.openalex_client import OpenAlexClient
from ingestion.pdf_extractor import PDFExtractor
from ingestion.pipeline import IngestionPipeline
from ingestion.updater import UpdateChecker
from storage.manager import StorageManager

load_dotenv()


class ResearchRadarScheduler:
    def __init__(self, config_path="config.yaml"):
        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)

        self.storage = StorageManager()
        self.pipeline = IngestionPipeline(config_path)
        self.summarizer = SummarizationAgent(self.storage)
        self.checker = UpdateChecker(
            self.storage, self.summarizer, config_path=config_path
        )
        self.scheduler = BackgroundScheduler()
        self.config_path = config_path

    def _daily_ingest(self):
        """Run daily ingestion: pipeline + summarization + report generation."""
        print(f"Starting daily ingest at {datetime.now().isoformat()}")

        # Run pipeline with queries from config
        pipeline = IngestionPipeline(self.config_path)
        result = pipeline.run()

        print(f"Ingestion result: found={result['found']}, inserted={result['inserted']}, skipped={result['skipped']}, rejected={result['rejected']}")

        # Summarize all pending papers
        summarized_count = self.summarizer.summarize_all_pending()
        print(f"Summarized {summarized_count} papers")

        # Get newly inserted papers for report
        papers = self.storage.get_papers_needing_summary()
        # Get the actual papers that were just inserted (they now have summaries)
        # Actually, get_papers_needing_summary returns papers where summary IS NULL
        # So we need to get the papers that were just inserted by checking run log
        run_logs = self.storage.get_all_run_logs(limit=1)
        if run_logs:
            last_run = run_logs[0]
            if last_run.papers_found and last_run.papers_inserted:
                # Get all arxiv_ids from this run
                all_ids = self.storage.get_all_arxiv_ids()
                # Get papers for these ids
                papers = []
                for arxiv_id in all_ids:
                    paper = self.storage.get_paper_by_arxiv_id(arxiv_id)
                    if paper:
                        papers.append(paper)

        # Generate report
        today_str = datetime.now().strftime("%Y-%m-%d")
        report = self.summarizer.generate_run_report(papers, today_str)

        # Save report to reports/YYYY-MM-DD.md
        os.makedirs("reports", exist_ok=True)
        report_path = f"reports/{today_str}.md"
        with open(report_path, "w") as f:
            f.write(report)
        print(f"Report saved to {report_path}")

        # Log the run with report info
        self.storage.log_run(
            status="success",
            papers_found=result["found"],
            papers_inserted=result["inserted"],
            papers_skipped=result["skipped"],
            notes=f"Daily ingest completed. Report saved to {report_path}",
        )

    def _weekly_update(self):
        """Run weekly update: check for paper updates + citation refresh."""
        print(f"Starting weekly update at {datetime.now().isoformat()}")

        # Check for updates
        result = self.checker.check_for_updates()
        print(f"Update check result: checked={result['checked']}, updated={result['updated']}, errors={result['errors']}")

        # Citation refresh
        refreshed = self.checker.citation_refresh()
        print(f"Citation refresh: {refreshed} papers updated")

        self.storage.log_run(
            status="update_check",
            papers_updated=refreshed,
            notes=f"Weekly update completed. Checked {result['checked']}, Updated {result['updated']}",
        )

    def start(self):
        """Start the scheduler with cron jobs."""
        print("Starting ResearchRadar scheduler...")

        # Get cron schedules from config
        ingest_cron = self.config.get("schedule", {}).get("ingest_cron", "0 8 * * *")
        update_cron = self.config.get("schedule", {}).get("update_cron", "0 9 * * 0")

        # Add jobs with CronTrigger
        self.scheduler.add_job(
            self._daily_ingest,
            CronTrigger.from_crontab(ingest_cron),
            id="daily_ingest",
            max_instances=1,
            replace_existing=True,
        )
        print(f"Scheduled daily ingest at cron: {ingest_cron}")

        self.scheduler.add_job(
            self._weekly_update,
            CronTrigger.from_crontab(update_cron),
            id="weekly_update",
            max_instances=1,
            replace_existing=True,
        )
        print(f"Scheduled weekly update at cron: {update_cron}")

        # Start the scheduler
        self.scheduler.start()
        print("Scheduler started. Press Ctrl+C to exit.")

        # Block with while True loop
        try:
            while True:
                time.sleep(60)
        except KeyboardInterrupt:
            print("\nShutting down scheduler...")
            self.scheduler.shutdown()


if __name__ == "__main__":
    scheduler = ResearchRadarScheduler()
    scheduler.start()
