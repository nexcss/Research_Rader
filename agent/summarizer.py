import os

from dotenv import load_dotenv
from ollama import Client

from storage.manager import StorageManager

load_dotenv()

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "batiai/gemma4-e2b:q4")

MODEL_OPTIONS = {
    "temperature": 0.2,
    "num_predict": 1024,
    "num_ctx": 4096,
}


class SummarizationAgent:
    def __init__(self, storage: StorageManager):
        self.storage = storage
        self.client = Client(host=OLLAMA_HOST)

    def summarize_paper(self, paper: dict) -> str:
        # Guard: if paper already has a summary, return it
        if paper.get("summary"):
            return paper["summary"]

        # Build context from abstract + pdf_text
        abstract = paper.get("abstract", "")
        pdf_text = paper.get("pdf_text", "")
        context = f"{abstract}\n\n{pdf_text}"
        context = context[:3000]

        prompt = f"""You are a scientific summarizer. Based ONLY on the provided paper content below, write a structured summary with exactly these four labeled sections. Do not add information not in the content.

Paper Title: {paper['title']}

Content:
{context}

Write the summary now using EXACTLY this format:
**Problem:** [one paragraph describing what problem this paper solves]
**Method:** [one paragraph describing the core method or contribution]
**Results:** [one paragraph describing key results or findings]
**Significance:** [one paragraph explaining why this matters for AI research]
"""

        try:
            response = self.client.chat(
                model=OLLAMA_MODEL,
                messages=[{"role": "user", "content": prompt}],
                options=MODEL_OPTIONS,
            )
            return response["message"]["content"].strip()
        except Exception:
            return ""

    def explain_paper(self, paper: dict, question: str) -> str:
        # Build context from abstract + summary + pdf_text
        abstract = paper.get("abstract", "")
        summary = paper.get("summary", "")
        pdf_text = paper.get("pdf_text", "")
        context = f"{abstract}\n\n{summary}\n\n{pdf_text}"
        context = context[:3500]

        prompt = f"""You are a research assistant. Answer the question below using ONLY the provided paper content. If the answer is not present in the content, say exactly: "This information is not available in the stored paper content."

Paper: {paper['title']}

Content:
{context}

Question: {question}

Answer:
"""

        try:
            response = self.client.chat(
                model=OLLAMA_MODEL,
                messages=[{"role": "user", "content": prompt}],
                options=MODEL_OPTIONS,
            )
            return response["message"]["content"].strip()
        except Exception:
            return "Unable to generate explanation."

    def generate_run_report(self, papers: list[dict], run_date: str) -> str:
        if not papers:
            return "No new papers ingested in this run."

        # Build numbered list of titles (max 20)
        titles = [p.get("title", "Unknown") for p in papers[:20]]
        numbered_titles = "\n".join(
            f"{i+1}. {title}" for i, title in enumerate(titles)
        )

        prompt = f"""You are a research analyst. Based on the following list of newly ingested AI/ML paper titles, identify the dominant research theme of this batch in 2-3 sentences. Then list the top 3 most significant papers and explain why each matters in one sentence.

Papers ingested on {run_date}:
{numbered_titles}

Report:
"""

        try:
            response = self.client.chat(
                model=OLLAMA_MODEL,
                messages=[{"role": "user", "content": prompt}],
                options=MODEL_OPTIONS,
            )
            response_text = response["message"]["content"].strip()
            return f"# ResearchRadar Run Report — {run_date}\n\n{response_text}"
        except Exception:
            return f"# Run Report — {run_date}\n\nReport generation failed."

    def summarize_all_pending(self) -> int:
        papers = self.storage.get_papers_needing_summary()
        count = 0

        for paper in papers:
            result = self.summarize_paper(paper)
            if result:  # Only update if summary was generated successfully
                self.storage.upsert_paper({**paper, "summary": result})
                count += 1

        return count
