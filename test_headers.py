from fastapi.testclient import TestClient
import pytest

from main import app


@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c


def test_headers_response_structure(client):
    resp = client.get("/headers")
    assert resp.status_code == 200
    data = resp.json()
    assert data.get("logged") is True
    assert isinstance(data.get("count"), int)


def test_header_increases_count(client):
    resp1 = client.get("/headers")
    c1 = resp1.json().get("count")

    resp2 = client.get("/headers", headers={"x-my-header": "hello"})
    c2 = resp2.json().get("count")

    # Adding one explicit header should increase the observed header count
    assert isinstance(c1, int)
    assert isinstance(c2, int)
    assert c2 >= c1 + 1
