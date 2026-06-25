#!/usr/bin/env python3
"""ResearchRadar CLI entrypoint."""

import argparse
import os
from datetime import datetime

from agent.summarizer import SummarizationAgent
from ingestion.pipeline import IngestionPipeline
from ingestion.updater import UpdateChecker
from storage.manager import StorageManager


def run_now():
    """Run full ingestion + summarization + save report."""
    print("Starting ResearchRadar pipeline...")

    # Run ingestion pipeline
    pipeline = IngestionPipeline()
    result = pipeline.run()
    print(
        f"Ingestion complete: found={result['found']}, "
        f"inserted={result['inserted']}, skipped={result['skipped']}, "
        f"rejected={result['rejected']}"
    )

    # Summarize all pending papers
    storage = StorageManager()
    agent = SummarizationAgent(storage)
    summarized = agent.summarize_all_pending()
    print(f"Summarized {summarized} papers")

    # Get papers for report ( papers that were just inserted )
    # Get all arxiv_ids and fetch their details
    all_ids = storage.get_all_arxiv_ids()
    papers = []
    for arxiv_id in all_ids:
        paper = storage.get_paper_by_arxiv_id(arxiv_id)
        if paper:
            papers.append(paper)

    # Generate and save report
    today_str = datetime.now().strftime("%Y-%m-%d")
    report = agent.generate_run_report(papers, today_str)

    os.makedirs("reports", exist_ok=True)
    report_path = f"reports/{today_str}.md"
    with open(report_path, "w") as f:
        f.write(report)
    print(f"Report saved to {report_path}")

    # Log the run
    storage.log_run(
        status="success",
        papers_found=result["found"],
        papers_inserted=result["inserted"],
        papers_skipped=result["skipped"],
        notes=f"CLI run completed. Report saved to {report_path}",
    )

    print("Run complete. Report saved.")


def check_updates():
    """Run update checker and citation refresh."""
    print("Starting update check...")

    storage = StorageManager()
    agent = SummarizationAgent(storage)
    checker = UpdateChecker(storage, agent)

    # Check for updates
    update_result = checker.check_for_updates()
    print(
        f"Update check complete: checked={update_result['checked']}, "
        f"updated={update_result['updated']}, errors={update_result['errors']}"
    )

    # Citation refresh
    refreshed = checker.citation_refresh()
    print(f"Citation refresh: {refreshed} papers updated")


def main():
    parser = argparse.ArgumentParser(description="ResearchRadar CLI")
    parser.add_argument(
        "--run-now", action="store_true", help="Run full ingestion + summarization"
    )
    parser.add_argument(
        "--headless", action="store_true", help="Alias for --run-now"
    )
    parser.add_argument(
        "--check-updates", action="store_true", help="Check for paper updates"
    )
    parser.add_argument(
        "--schedule", action="store_true", help="Start the scheduler"
    )
    parser.add_argument(
        "--interface", action="store_true", help="Start the Streamlit interface"
    )

    args = parser.parse_args()

    if args.run_now or args.headless:
        run_now()
    elif args.check_updates:
        check_updates()
    elif args.schedule:
        from ingestion.scheduler import ResearchRadarScheduler

        scheduler = ResearchRadarScheduler()
        scheduler.start()
    elif args.interface:
        import streamlit

        # Import and run the app
        import interface.app

        # Override sys.argv to prevent streamlit from parsing our args
        import sys

        sys.argv = ["streamlit", "run", "interface/app.py", "--server.headless=true"]
        streamlit.webbrowser.launch_browser()
        interface.app.main()
    else:
        # Default: just initialize storage and show usage
        StorageManager()
        print("Storage initialized OK. Use --run-now, --check-updates, or --schedule.")


if __name__ == "__main__":
    main()
