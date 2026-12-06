from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_get_gists():
    response = client.get("/octocat")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0