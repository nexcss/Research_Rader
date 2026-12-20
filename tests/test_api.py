import pytest
from fastapi.testclient import TestClient
from api.server import app, storage

client = TestClient(app)

@pytest.fixture(autouse=True)
def setup_test_paper():
    storage.upsert_paper({
        "arxiv_id": "2607.06565",
        "title": "ELSA3D: Enhanced Large-Scale 3D",
        "authors": "Author A",
        "abstract": "Test abstract about 3D intelligence.",
        "pdf_text": "Full text of ELSA3D paper.",
        "summary": "Summary of ELSA3D."
    })

def test_get_paper_by_arxiv_id():
    arxiv_id = "2607.06565"
    response = client.get(f"/api/papers/{arxiv_id}")
    assert response.status_code == 200
    data = response.json()
    assert "title" in data
    assert "arxiv_id" in data
    assert data["arxiv_id"] == arxiv_id

def test_search_papers():
    response = client.get("/api/search?q=transformer")
    assert response.status_code == 200
    data = response.json()
    assert "results" in data
    assert isinstance(data["results"], list)

def test_upload_paper_file():
    file_content = b"%PDF-1.4 1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj 2 0 obj<</Type/Pages/Kids[3 0 R]/Count 1>>endobj 3 0 obj<</Type/Page/MediaBox[0 0 612 792]>>endobj xref\n0 4\n0000000000 65535 f \n0000000009 00000 n \n0000000057 00000 n \n0000000114 00000 n \ntrailer<</Size 4/Root 1 0 R>>\nstartxref\n173\n%%EOF"
    files = {"file": ("dummy.pdf", file_content, "application/pdf")}
    response = client.post("/api/upload", files=files)
    assert response.status_code == 200
    res_data = response.json()
    assert res_data["status"] == "ACCEPTED"
    assert "arxiv_id" in res_data

def test_repair_pipeline():
    response = client.post("/api/pipeline/repair")
    assert response.status_code == 200
    res_data = response.json()
    assert res_data["status"] == "STARTED"
    assert "run_id" in res_data

def test_paper_intro():
    arxiv_id = "2607.06565"
    response = client.post(f"/api/papers/{arxiv_id}/intro")
    assert response.status_code == 200
    data = response.json()
    assert "answer" in data
    assert len(data["answer"]) > 0

    res_404 = client.post("/api/papers/nonexistent_xyz/intro")
    assert res_404.status_code == 404

def test_ask_paper_with_history():
    arxiv_id = "2607.06565"
    payload = {
        "arxiv_id": arxiv_id,
        "query": "Can you explain the main idea?",
        "history": [
            {"role": "assistant", "content": "Welcome to ELSA3D overview."}
        ]
    }
    response = client.post("/api/ask", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "answer" in data
    assert len(data["answer"]) > 0

    res_404 = client.post("/api/ask", json={"arxiv_id": "nonexistent_xyz", "query": "hello"})
    assert res_404.status_code == 404
