# interface/app.py

import streamlit as st
from storage.log_manager import LogManager
from storage.manager import StorageManager
from datetime import datetime, timedelta
import pandas as pd

st.set_page_config(page_title="ResearchRadar Analytics", layout="wide")

# Initialize storage
storage = StorageManager()
session = storage.get_session()
log_mgr = LogManager(session)

st.title("ResearchRadar Dashboard & Analytics")
st.write("Welcome to ResearchRadar's automated research paper pipeline and monitoring dashboard.")

# Add sidebar analytics section
with st.sidebar:
    st.title("📊 Analytics & Debugging")
    
    tab1, tab2, tab3 = st.tabs(["Run History", "Dedup Trends", "Debug Paper"])
    
    # === TAB 1: Run History ===
    with tab1:
        st.subheader("Recent Runs")
        days = st.slider("Last N days", 1, 90, 30)
        runs = log_mgr.get_recent_runs(days=days)
        
        if runs:
            df = pd.DataFrame([
                {
                    'Run ID': r['run_id'],
                    'Papers Discovered': r['papers_discovered'],
                    'Deduplicated': r['papers_deduplicated'],
                    'Summaries': r['summaries_generated'],
                    'Errors': r['errors'],
                    'Duration (s)': r['duration_seconds'],
                }
                for r in runs
            ])
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No runs found")
    
    # === TAB 2: Dedup Trends ===
    with tab2:
        st.subheader("Deduplication Trends")
        days = st.slider("Last N days", 1, 90, 30, key="dedup_slider")
        
        start_date = datetime.utcnow() - timedelta(days=days)
        end_date = datetime.utcnow()
        
        metrics = log_mgr.get_metrics_range(start_date, end_date)
        
        if metrics:
            df = pd.DataFrame([
                {
                    'Date': m.date,
                    'Discovered': m.papers_discovered,
                    'Deduplicated': m.papers_deduplicated,
                    'Summarized': m.papers_summarized,
                }
                for m in metrics
            ])
            
            st.line_chart(df.set_index('Date')[['Discovered', 'Deduplicated']])
        else:
            st.info("No metrics available")
    
    # === TAB 3: Debug Paper ===
    with tab3:
        st.subheader("Debug Paper Lifecycle")
        paper_id = st.number_input("Paper ID", min_value=1, step=1)
        
        if st.button("Trace Paper"):
            report = log_mgr.debug_paper_lifecycle(int(paper_id))
            st.code(report, language="text")
