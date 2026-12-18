import fitz
import tempfile
import requests
from utils.logger import get_logger

class PDFExtractor:
    MAX_SIZE_BYTES = 15 * 1024 * 1024  # 15MB
    MAX_PAGES = 2
    MAX_CHARS = 3000
    TIMEOUT = 30

    def __init__(self, max_pages: int = 2, max_chars: int = 3000):
        self.MAX_PAGES = max_pages
        self.MAX_CHARS = max_chars
        self.logger = get_logger("ingestion.pdf")

    def extract(self, pdf_url: str) -> str:
        try:
            head = requests.head(pdf_url, timeout=10, allow_redirects=True)
            size = int(head.headers.get("Content-Length", 0))
            if size > self.MAX_SIZE_BYTES:
                self.logger.warning(
                    f"PDF skipped — size {size/1e6:.1f}MB exceeds "
                    f"{self.MAX_SIZE_BYTES/1e6}MB gate: {pdf_url}")
                return ""
            resp = requests.get(pdf_url, timeout=self.TIMEOUT)
            resp.raise_for_status()
            with tempfile.NamedTemporaryFile(
                    suffix=".pdf", delete=True) as f:
                f.write(resp.content)
                f.flush()
                doc = fitz.open(f.name)
                text = ""
                for i, page in enumerate(doc):
                    if i >= self.MAX_PAGES:
                        break
                    text += page.get_text()
                return text[:self.MAX_CHARS]
        except Exception as e:
            self.logger.warning(
                f"PDF extraction failed for {pdf_url}: {e}")
            return ""   # always return string, never raise
