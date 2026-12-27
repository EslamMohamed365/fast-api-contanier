from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"Hello": "World"}


def test_read_item():
    response = client.get("/items/5", params={"q": "search"})
    assert response.status_code == 200
    assert response.json() == {"item_id": 5, "q": "search"}


def test_read_item_without_query():
    response = client.get("/items/5")
    assert response.status_code == 200
    assert response.json() == {"item_id": 5, "q": None}


def test_update_item():
    response = client.put("/items/3", json={"name": "Widget", "price": 9.99})
    assert response.status_code == 200
    assert response.json() == {"item_name": "Widget", "item_id": 3}


def test_update_item_rejects_invalid_body():
    response = client.put("/items/3", json={"name": "Widget"})
    assert response.status_code == 422
