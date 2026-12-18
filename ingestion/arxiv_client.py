import re
import requests
import xml.etree.ElementTree as ET
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from utils.logger import get_logger

class ArxivClient:
    def __init__(self):
        self.logger = get_logger("ingestion.arxiv")
        self.base_url = "http://export.arxiv.org/api/query"
        self.ns = {
            'atom': 'http://www.w3.org/2005/Atom',
            'arxiv': 'http://arxiv.org/schemas/atom'
        }

    def _parse_entry(self, entry) -> dict:
        arxiv_id_v = entry.find('atom:id', self.ns).text.split('/abs/')[-1]
        arxiv_id = re.sub(r'v\d+$', '', arxiv_id_v)
        version = 1
        if 'v' in arxiv_id_v:
            try:
                version = int(arxiv_id_v.split('v')[-1])
            except (ValueError, IndexError):
                version = 1

        pdf_elem = entry.find('atom:link[@title="pdf"]', self.ns)
        pdf_url = pdf_elem.attrib['href'] if pdf_elem is not None else f"https://arxiv.org/pdf/{arxiv_id}.pdf"

        pub_text = entry.find('atom:published', self.ns).text.strip().replace('Z', '+00:00')
        upd_text = entry.find('atom:updated', self.ns).text.strip().replace('Z', '+00:00')

        return {
            "arxiv_id": arxiv_id,
            "version": version,
            "title": entry.find('atom:title', self.ns).text.strip(),
            "authors": ", ".join([author.find('atom:name', self.ns).text for author in entry.findall('atom:author', self.ns)]),
            "abstract": entry.find('atom:summary', self.ns).text.strip(),
            "source_url": entry.find('atom:id', self.ns).text.strip(),
            "pdf_url": pdf_url,
            "published_date": __import__("datetime").datetime.fromisoformat(pub_text),
            "updated_date": __import__("datetime").datetime.fromisoformat(upd_text),
            "categories": ", ".join([cat.attrib['term'] for cat in entry.findall('atom:category', self.ns)])
        }

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=4, max=30),
        retry=retry_if_exception_type(requests.exceptions.RequestException)
    )
    def fetch_by_ids(self, id_list: list[str]) -> list[dict]:
        if not id_list:
            return []
        params = {
            "id_list": ",".join(id_list),
            "max_results": len(id_list)
        }
        try:
            response = requests.get(self.base_url, params=params, timeout=30)
            response.raise_for_status()

            root = ET.fromstring(response.content)
            results = []
            for entry in root.findall('atom:entry', self.ns):
                results.append(self._parse_entry(entry))
            return results
        except requests.exceptions.RequestException as e:
            self.logger.error(f"arXiv API fetch_by_ids request failed: {e}", exc_info=True)
            return []
        except ET.ParseError as e:
            self.logger.error(f"Failed to parse arXiv XML response in fetch_by_ids: {e}", exc_info=True)
            return []
        except Exception as e:
            self.logger.error(f"Unexpected error in ArxivClient.fetch_by_ids: {e}", exc_info=True)
            return []

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=4, max=30),
        retry=retry_if_exception_type(requests.exceptions.RequestException)
    )
    def search(self, query: str, max_results: int = 30) -> list[dict]:
        params = {
            "search_query": query,
            "start": 0,
            "max_results": max_results,
            "sortBy": "submittedDate",
            "sortOrder": "descending"
        }
        try:
            response = requests.get(self.base_url, params=params, timeout=30)
            response.raise_for_status()
            
            root = ET.fromstring(response.content)
            results = []
            for entry in root.findall('atom:entry', self.ns):
                results.append(self._parse_entry(entry))
            
            self.logger.info(f"arXiv search for '{query}' found {len(results)} results.")

            try:
                from utils.event_bus import get_event_bus
                event_bus = get_event_bus()
            except Exception:
                event_bus = None

            for paper_dict in results:
                if event_bus:
                    correlation_id = f"arxiv_{paper_dict['arxiv_id']}"
                    try:
                        event_bus.emit(
                            event_type='paper_discovered',
                            correlation_id=correlation_id,
                            source='arxiv',
                            paper_id=None,
                            metadata={
                                'title': paper_dict['title'],
                                'authors': paper_dict['authors'][:100] if paper_dict.get('authors') else '',
                                'url': paper_dict.get('pdf_url'),
                                'query': query
                            },
                            severity='INFO'
                        )
                    except Exception as ev_err:
                        self.logger.warning(f"Failed to emit paper_discovered event: {ev_err}")

            return results
        except requests.exceptions.RequestException as e:
            self.logger.error(f"arXiv API request failed: {e}", exc_info=True)
            return []
        except ET.ParseError as e:
            self.logger.error(f"Failed to parse arXiv XML response: {e}", exc_info=True)
            return []
        except Exception as e:
            self.logger.error(f"An unexpected error occurred in ArxivClient.search: {e}", exc_info=True)
            return []

