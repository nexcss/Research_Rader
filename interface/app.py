import os
import time
from datetime import datetime

import streamlit as st
import yaml
from dotenv import load_dotenv

from agent.summarizer import SummarizationAgent
from ingestion.pipeline import IngestionPipeline
from ingestion.updater import UpdateChecker
from storage.manager import StorageManager

load_dotenv()

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "batiai/gemma4-e2b:q4")


@st.cache_resource
def get_storage():
    return StorageManager()


@st.cache_resource
def get_agent():
    return SummarizationAgent(get_storage())


def dashboard_page():
    """Dashboard page showing overview statistics and latest report."""
    st.title("ResearchRadar 🔭")

    storage = get_storage()

    # Paper counts
    total_papers = len(storage.get_all_arxiv_ids())
    papers_needing_summary = len(storage.get_papers_needing_summary())

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total Papers", total_papers)
    with col2:
        st.metric("Needing Summary", papers_needing_summary)

    # Latest run report
    st.subheader("Latest Run Report")
    reports_dir = "reports"
    if os.path.exists(reports_dir):
        report_files = sorted(glob.glob(os.path.join(reports_dir, "*.md")))
        if report_files:
            latest_report = report_files[-1]
            with open(latest_report, "r") as f:
                report_content = f.read()
            st.markdown(report_content)
        else:
            st.info("No run reports yet.")
    else:
        st.info("No run reports yet.")

    # Refresh button
    if st.button("Refresh"):
        st.rerun()


def browse_papers_page():
    """Browse papers with semantic search."""
    st.title("Browse Papers")

    storage = get_storage()

    # Search bar
    query = st.text_input("Search papers...")

    if query:
        results = storage.search_similar(query, n_results=10)

        if results:
            st.subheader(f"Found {len(results)} papers")
            for i, paper in enumerate(results):
                with st.expander(f"**{paper.get('title', 'Untitled')}**"):
                    st.write(f"**Authors:** {paper.get('authors', 'N/A')}")
                    st.write(f"**Published:** {paper.get('published_date', 'N/A')}")
                    st.write(f"**arXiv ID:** {paper.get('arxiv_id', 'N/A')}")
                    st.write(f"**Citation Count:** {paper.get('citation_count', 0)}")
                    st.write(f"**Abstract:** {paper.get('abstract', 'N/A')[:500]}...")
                    summary = paper.get("summary", "Not yet summarized")
                    if summary != "Not yet summarized" and summary:
                        st.write(f"**Summary:** {summary[:500]}...")
                    else:
                        st.write("**Summary:** Not yet summarized")
        else:
            st.info("No papers found matching your search.")
    else:
        st.info("Enter a search query above to find papers.")


def ask_paper_page():
    """Ask questions about a specific paper."""
    st.title("Ask a Paper")

    storage = get_storage()
    agent = get_agent()

    arxiv_id = st.text_input("arXiv ID (e.g. 2312.04567)")
    question = st.text_area("Your question")

    if st.button("Get Answer"):
        if not arxiv_id:
            st.error("Please enter an arXiv ID.")
            return
        if not question:
            st.error("Please enter a question.")
            return

        paper = storage.get_paper_by_arxiv_id(arxiv_id)

        if paper is None:
            st.error("Paper not found in database.")
            return

        # Get answer using agent's explain_paper method
        with st.spinner("Generating answer..."):
            answer = agent.explain_paper(paper, question)

        st.subheader("Answer")
        st.write(answer)


def run_now_page():
    """Manual pipeline run options."""
    st.title("Run Now")

    # Import needed modules for buttons
    import glob

    # Cache storage and agent for button callbacks
    storage = get_storage()
    agent = get_agent()

    # Ensure reports directory exists
    os.makedirs("reports", exist_ok=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("Run Ingestion Now"):
            with st.spinner("Running pipeline..."):
                pipeline = IngestionPipeline()
                result = pipeline.run()
            st.success(
                f"Done! Found: {result['found']}, Inserted: {result['inserted']}, Skipped: {result['skipped']}, Rejected: {result['rejected']}"
            )

    with col2:
        if st.button("Check for Updates"):
            with st.spinner("Checking for updates..."):
                checker = UpdateChecker(storage, agent)
                result = checker.check_for_updates()
            st.success(
                f"Checked: {result['checked']}, Updated: {result['updated']}, Errors: {result['errors']}"
            )

    with col3:
        if st.button("Summarize Pending Papers"):
            with st.spinner("Summarizing..."):
                count = agent.summarize_all_pending()
            st.success(f"Summarized {count} papers.")


def main():
    """Main Streamlit app entry point."""
    # Import glob at top level for dashboard page
    global glob
    import glob as glob_module
    globals()["glob"] = glob_module

    # Page navigation
    page = st.sidebar.radio("Pages", ["Dashboard", "Browse Papers", "Ask a Paper", "Run Now"])

    if page == "Dashboard":
        dashboard_page()
    elif page == "Browse Papers":
        browse_papers_page()
    elif page == "Ask a Paper":
        ask_paper_page()
    elif page == "Run Now":
        run_now_page()


if __name__ == "__main__":
    main()
