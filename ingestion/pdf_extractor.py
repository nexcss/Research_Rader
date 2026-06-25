import fitz
import requests


class PDFExtractor:
    def __init__(self, max_pages: int = 2, max_chars: int = 3000):
        self.max_pages = max_pages
        self.max_chars = max_chars

    def extract(self, arxiv_id: str) -> str:
        url = f"https://arxiv.org/pdf/{arxiv_id}.pdf"
        try:
            response = requests.get(url, timeout=30)
            if response.status_code != 200:
                return ""

            doc = fitz.open(stream=response.content, filetype="pdf")
            num_pages = min(self.max_pages, len(doc))
            text = ""
            for page_num in range(num_pages):
                page = doc[page_num]
                text += page.get_text()
                if page_num < num_pages - 1:
                    text += "\n"

            doc.close()
            return text[: self.max_chars]
        except Exception:
            return ""
