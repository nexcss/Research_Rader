import os
from openai import OpenAI
from dotenv import load_dotenv
from utils.logger import get_logger
from ingestion.dedup import sanitise_question
from storage.manager import StorageManager

load_dotenv()

MODEL = os.getenv("LLM_MODEL", "meta-llama/Llama-3-8b-chat-hf")
LLM_BASE_URL = os.getenv("LLM_BASE_URL", "https://api.together.xyz/v1")
LLM_API_KEY = os.getenv("LLM_API_KEY", "REDACTED_KEY")

class SummarizationAgent:
    def __init__(self, storage_manager=None):
        self.logger = get_logger("agent.summarizer")
        self.client = OpenAI(
            base_url=LLM_BASE_URL,
            api_key=LLM_API_KEY if LLM_API_KEY else "dummy-key-for-local"
        )
        self.storage = storage_manager

    def _chat(self, system: str, user: str) -> str:
        try:
            response = self.client.chat.completions.create(
                model=MODEL,
                messages=[
                    {"role": "system", "content": system},
                    {"role": "user",   "content": user}
                ],
                temperature=0.2,
                max_tokens=2048
            )
            
            # Record token usage if storage is available
            if self.storage and hasattr(response, 'usage') and response.usage:
                tokens_used = getattr(response.usage, 'total_tokens', 0)
                if tokens_used > 0:
                    self.storage.record_token_usage(tokens_used)

            return response.choices[0].message.content
        except Exception as e:
            self.logger.error(f"LLM call failed: {e}", exc_info=True)
            return ""

    def summarize_paper(self, title: str, authors: str, abstract: str, pdf_text: str) -> str:
        system = ("You are a research assistant. Summarize only using the provided text. "
                  "Do not add information not in the source.")
        user = (f"Title: {title}\n"
                f"Authors: {authors}\n"
                f"Abstract: {abstract}\n"
                f"PDF Text: {pdf_text}")
        
        prompt = (
            "Based on the provided text, generate a structured summary with four labeled sections:\n"
            "- What problem does this paper solve? (2 sentences)\n"
            "- What is the core method or contribution? (3 sentences)\n"
            "- What are the key results? (2 sentences)\n"
            "- Why does this matter for AI research? (1 sentence)"
        )
        
        full_user_prompt = f"{user}\n\n{prompt}"
        return self._chat(system, full_user_prompt)

    def explain_paper(self, paper_record: dict, raw_question: str) -> str:
        question = sanitise_question(raw_question)
        if not question:
            return "Question was empty or contained invalid characters."
        
        system = (
            "You are a research assistant. Answer using ONLY the "
            "paper content provided. Cite specific claims. If the "
            "answer is not present, say: 'This information is not "
            "in the stored paper content.' Do not invent details."
        )
        user = (
            f"Paper: {paper_record['title']}\n"
            f"Abstract: {paper_record['abstract']}\n"
            f"Summary on file: {paper_record.get('summary', '')}\n\n"
            f"Question: {question}"
        )
        return self._chat(system, user)

    def repair_missing_summaries(self, storage_manager: StorageManager) -> int:
        papers = storage_manager.get_papers_missing_summaries()
        self.logger.info(
            f"Repair: found {len(papers)} papers with NULL summary")
        repaired = 0
        for paper_dict in papers:
            # The __dict__ from get_papers_missing_summaries may contain state
            paper = {k: v for k, v in paper_dict.items() if not k.startswith('_')}
            summary = self.summarize_paper(
                title=paper['title'],
                authors=paper.get('authors', ''),
                abstract=paper.get('abstract', ''),
                pdf_text=paper.get('pdf_text', '')
            )
            if summary:
                # Need an update_summary method in StorageManager
                # I will add it in this phase, although it is not explicitly asked for
                # It is required by this method.
                if hasattr(storage_manager, 'update_summary'):
                    storage_manager.update_summary(paper['arxiv_id'], summary)
                    repaired += 1
                    self.logger.info(f"Repaired summary for: {paper['arxiv_id']}")
                else:
                    self.logger.error("storage_manager does not have update_summary method.")

        self.logger.info(f"Repair complete: {repaired}/{len(papers)}")
        return repaired
        
    def generate_run_report(self, papers: list[dict], run_date: str) -> str:
        if not papers:
            return "No new papers ingested in this run."

        titles = "\n".join([f"- {p['title']}" for p in papers])
        system_prompt = "You are a research analyst. Given a list of paper titles, identify the dominant theme in 2-3 sentences."
        user_prompt = f"Papers from {run_date}:\n{titles}"
        
        theme = self._chat(system_prompt, user_prompt)
        report = f"# ResearchRadar Run Report: {run_date}\n\n"
        report += f"**Dominant Theme:** {theme}\n\n"
        report += "**Papers Ingested:**\n"
        report += titles
        
        return report
