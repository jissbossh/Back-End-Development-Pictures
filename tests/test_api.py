import pytest
from app import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_health(client):
    rv = client.get('/health')
    assert rv.status_code == 200
    assert rv.get_json()["status"] == "OK"

def test_count(client):
    rv = client.get('/count')
    assert rv.status_code == 200
    assert "count" in rv.get_json()
# ... (otras pruebas)