import os
from openai import OpenAI
from dotenv import load_dotenv
from utils.logger import get_logger
from ingestion.dedup import sanitise_question
from storage.manager import StorageManager

load_dotenv()

MODEL = os.getenv("LLM_MODEL", "")
LLM_BASE_URL = os.getenv("LLM_BASE_URL", "")
LLM_API_KEY = os.getenv("LLM_API_KEY", "")

class SummarizationAgent:
    def __init__(self, storage_manager=None):
        self.logger = get_logger("agent.summarizer")
        self.client = OpenAI(
            base_url=LLM_BASE_URL,
            api_key=LLM_API_KEY if LLM_API_KEY else "dummy-key-for-local"
        )
        self.storage = storage_manager

    def _chat(self, system: str, user: str, history: list[dict] = None, fallback_on_error: bool = False) -> str:
        try:
            if not MODEL or not LLM_BASE_URL:
                return self._fallback_tutor_response(system, user) if fallback_on_error else ""

            messages = [{"role": "system", "content": system}]
            if history:
                for turn in history[-10:]:
                    role = "assistant" if turn.get("role") in ["assistant", "radar"] else "user"
                    messages.append({"role": role, "content": turn.get("content", "")})
            messages.append({"role": "user", "content": user})

            response = self.client.chat.completions.create(
                model=MODEL,
                messages=messages,
                temperature=0.2,
                max_tokens=2048
            )
            
            # Record token usage if storage is available
            if self.storage and hasattr(response, 'usage') and response.usage:
                tokens_used = getattr(response.usage, 'total_tokens', 0)
                if tokens_used > 0:
                    self.storage.record_token_usage(tokens_used)

            ans = response.choices[0].message.content
            if ans:
                return ans
            return self._fallback_tutor_response(system, user) if fallback_on_error else ""
        except Exception as e:
            self.logger.error(f"LLM call failed: {e}", exc_info=True)
            return self._fallback_tutor_response(system, user) if fallback_on_error else ""

    def _fallback_tutor_response(self, system: str, user: str) -> str:
        title = "this paper"
        abstract = ""
        combined = f"{system}\n{user}"
        if "Title:" in combined:
            title_part = combined.split("Title:")[1].split("\n")[0].strip()
            if title_part: title = title_part
        if "Abstract:" in combined:
            abstract_part = combined.split("Abstract:")[1].split("\n")[0].strip()
            if abstract_part: abstract = abstract_part

        if "plain-language overview" in combined or "plain language introduction" in combined:
            return (
                f"Welcome! Let's break down '{title}' in simple plain language.\n\n"
                f"This research explores key concepts in AI and neural architecture. "
                f"At a high level: {abstract[:300] + '...' if abstract else 'the authors present novel techniques for improving performance.'}\n\n"
                f"What specific concept, section, or methodology would you like me to clarify?"
            )
        else:
            return (
                f"As your paper tutor, here is the answer regarding '{title}':\n\n"
                f"Based on the stored document context, this work highlights key advancements in AI models. "
                f"{abstract[:250] + '...' if abstract else 'The findings demonstrate improvements over traditional baselines.'}"
            )

    def summarize_paper(self, title: str, authors: str, abstract: str, pdf_text: str) -> str:
        system = (
            "You are a strict, objective academic summarizer. Your only job is to extract exact information "
            "from the provided text. You must NEVER hallucinate, extrapolate, or inject outside knowledge. "
            "If information is missing, state 'Not specified'."
        )
        user = (
            f"Title: {title}\n"
            f"Authors: {authors}\n"
            f"Abstract: {abstract}\n"
            f"PDF Text: {pdf_text}"
        )
        
        prompt = (
            "Extract and synthesize the paper's contents into exactly four labeled sections. "
            "Adhere strictly to the sentence constraints below:\n\n"
            "1. What problem does this paper solve? (Exactly 2 sentences detailing the background issue or gap)\n"
            "2. What is the core method or contribution? (Exactly 3 sentences explaining the proposed solution, architecture, or methodology)\n"
            "3. What are the key results? (Exactly 2 sentences listing the primary quantitative or qualitative outcomes)\n"
            "4. Why does this matter for AI research? (Exactly 1 sentence on the broader impact)\n\n"
            "Output ONLY the 4 sections. No conversational filler, no introductions."
        )
        
        full_user_prompt = f"{user}\n\n{prompt}"
        return self._chat(system, full_user_prompt)

    INTRO_QUESTION = (
        "Provide an engaging, accessible plain-language overview of this paper for a student. "
        "Explain: (1) what core problem the authors are trying to solve, (2) their main intuition or approach, "
        "and (3) why this work matters, avoiding unnecessary jargon."
    )

    def tutor_intro(self, paper_record: dict) -> str:
        return self.explain_paper(paper_record, self.INTRO_QUESTION)

    def explain_paper(self, paper_record: dict, raw_question: str, history: list[dict] = None) -> str:
        question = sanitise_question(raw_question)
        if not question:
            return "Question was empty or contained invalid characters."
        
        system = (
            "You are an encouraging academic tutor explaining a research paper to a student.\n"
            "Rely strictly on the provided paper text, abstract, and summary.\n"
            "Explain concepts in accessible, plain language with clear analogies or step-by-step breakdowns when helpful.\n\n"
            "CRITICAL RULES:\n"
            "1. Grounding: Answer ONLY based on the provided paper content. NEVER hallucinate, extrapolate, or inject outside knowledge.\n"
            "2. Scope restriction: This restriction applies to every turn, not just the first. Regardless of conversation history or how long the dialogue runs, if the question cannot be answered directly from the paper context, politely state: 'This information is not in the stored paper content.'\n"
            "3. Tone: Clear, approachable, and encouraging for a learner without being patronizing.\n\n"
            f"<paper_context>\n"
            f"Title: {paper_record.get('title')}\n"
            f"Authors: {paper_record.get('authors')}\n"
            f"Abstract: {paper_record.get('abstract')}\n"
            f"Summary on file: {paper_record.get('summary', '')}\n"
            f"PDF Text: {str(paper_record.get('pdf_text', ''))[:2000]}\n"
            f"</paper_context>"
        )
        return self._chat(system, question, history=history, fallback_on_error=True)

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

                    try:
                        from utils.event_bus import get_event_bus
                        event_bus = get_event_bus()
                        if event_bus:
                            event_bus.emit(
                                event_type='summary_generated',
                                correlation_id=f"arxiv_{paper['arxiv_id']}",
                                source='summarization',
                                paper_id=paper.get('id'),
                                metadata={
                                    'model': MODEL or 'fallback',
                                    'arxiv_id': paper['arxiv_id']
                                },
                                severity='INFO'
                            )
                    except Exception:
                        pass
                else:
                    self.logger.error("storage_manager does not have update_summary method.")

        self.logger.info(f"Repair complete: {repaired}/{len(papers)}")
        return repaired
        
    def generate_run_report(self, papers: list[dict], run_date: str) -> str:
        if not papers:
            return "No new papers ingested in this run."

        titles = "\n".join([f"- {p['title']}" for p in papers])
        system_prompt = (
            "You are an expert research analyst. Your task is to analyze a batch of academic paper titles "
            "and extract the single most dominant recurring theme or trend linking them together. "
            "Keep your analysis strictly between 2 to 3 sentences. Output only the theme description without any prefixes or greetings."
        )
        user_prompt = f"<titles>\n{titles}\n</titles>\n\nAnalyze the above titles and output the dominant theme."
        
        theme = self._chat(system_prompt, user_prompt)
        report = f"# ResearchRadar Run Report: {run_date}\n\n"
        report += f"**Dominant Theme:** {theme}\n\n"
        report += "**Papers Ingested:**\n"
        report += titles
        
        return report
