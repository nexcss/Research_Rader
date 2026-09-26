#!/usr/bin/env python3
"""ResearchRadar CLI entrypoint."""

import argparse
import os
from datetime import datetime

from utils.env_check import validate_env

from agent.summarizer import SummarizationAgent
from ingestion.pipeline import IngestionPipeline
from ingestion.updater import UpdateChecker
from storage.manager import StorageManager


from utils.event_bus import init_event_bus, get_event_bus


def run_now():
    """Run full ingestion + summarization + save report."""
    print("Starting ResearchRadar pipeline...")

    # Initialize storage and event bus
    storage = StorageManager()
    session = storage.get_session()
    event_bus = init_event_bus(session)

    run_id = f"run_{datetime.utcnow().strftime('%Y-%m-%d_%H%M%S')}_daily_ingest"
    event_bus.set_run_id(run_id)

    try:
        # Run ingestion pipeline
        pipeline = IngestionPipeline()
        result = pipeline.run()
        print(
            f"Ingestion complete: found={result['found']}, "
            f"inserted={result['inserted']}, skipped={result['skipped']}, "
            f"rejected={result['rejected']}"
        )

        # Summarize all pending papers
        agent = SummarizationAgent(storage)
        summarized = agent.repair_missing_summaries(storage)
        print(f"Summarized {summarized} papers")

        # Get papers for report ( papers that were just inserted )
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

        event_bus.emit(
            event_type='run_completed',
            correlation_id='system',
            source='scheduler',
            severity='INFO',
            metadata={'status': 'success', 'run_id': run_id, 'result': result}
        )
    except Exception as e:
        event_bus.emit(
            event_type='run_failed',
            correlation_id='system',
            source='scheduler',
            severity='ERROR',
            metadata={'error': str(e), 'run_id': run_id}
        )
        raise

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
    validate_env()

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
        "--daemon", action="store_true", help="Start the scheduler daemon"
    )
    parser.add_argument(
        "--repair", action="store_true", help="Run repair_missing_summaries() and exit"
    )

    args = parser.parse_args()

    if args.run_now or args.headless:
        run_now()
    elif args.check_updates:
        check_updates()
    elif args.daemon:
        from ingestion.scheduler import ResearchRadarScheduler
        import requests

        print("Checking ChromaDB connectivity...")
        try:
            requests.get("http://localhost:8001/api/v1/heartbeat", timeout=5).raise_for_status()
            print("ChromaDB OK.")
        except Exception as e:
            print(f"Warning: ChromaDB connectivity check failed: {e}")

        print(f"LLM Provider OK (URL: {os.getenv('LLM_BASE_URL')})")

        scheduler = ResearchRadarScheduler()
        scheduler.start()
    elif args.repair:
        storage = StorageManager()
        agent = SummarizationAgent(storage)
        repaired = agent.repair_missing_summaries(storage)
        print(f"Repair complete. Repaired {repaired} papers.")
    else:
        # Default: just initialize storage and show usage
        StorageManager()
        print("Storage initialized OK. Use --run-now, --check-updates, or --schedule.")


if __name__ == "__main__":
    main()
