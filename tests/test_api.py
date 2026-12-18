from fastapi.testclient import TestClient
from api.server import app

client = TestClient(app)

def test_get_paper_by_arxiv_id():
    # Arrange
    arxiv_id = "2607.06565"
    
    # Act
    response = client.get(f"/api/papers/{arxiv_id}")
    
    # Assert
    assert response.status_code == 200
    data = response.json()
    assert "title" in data
    assert "arxiv_id" in data
    assert data["arxiv_id"] == arxiv_id

def test_search_papers():
    # Act
    response = client.get("/api/search?q=transformer")
    
    # Assert
    assert response.status_code == 200
    data = response.json()
    assert "results" in data
    assert isinstance(data["results"], list)

def test_upload_paper_file():
    # Arrange
    file_content = b"%PDF-1.4 dummy pdf content"
    files = {"file": ("dummy.pdf", file_content, "application/pdf")}
    data = {"title": "Test Title", "author": "Test Author", "field": "AI"}
    
    # Act
    response = client.post("/api/upload", files=files, data=data)
    
    # Assert
    assert response.status_code == 200
    res_data = response.json()
    assert res_data["status"] == "ACCEPTED"
    assert "run_id" in res_data

def test_repair_pipeline():
    from api.server import active_tasks
    active_tasks.clear()
    # Act
    response = client.post("/api/pipeline/repair")
    
    # Assert
    assert response.status_code == 200
    res_data = response.json()
    assert res_data["status"] == "ACCEPTED"
    assert "run_id" in res_data

def test_paper_intro():
    arxiv_id = "2607.06565"
    response = client.post(f"/api/papers/{arxiv_id}/intro")
    assert response.status_code == 200
    data = response.json()
    assert "answer" in data
    assert len(data["answer"]) > 0

    # 404 for nonexistent paper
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

    # 404 for nonexistent paper
    res_404 = client.post("/api/ask", json={"arxiv_id": "nonexistent_xyz", "query": "hello"})
    assert res_404.status_code == 404
