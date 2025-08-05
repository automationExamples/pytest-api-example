import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_get_single_user():
    response = requests.get(f"{BASE_URL}/users/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert "username" in data

def test_create_post():
    payload = {
        "title": "foo",
        "body": "bar",
        "userId": 1
    }
    response = requests.post(f"{BASE_URL}/posts", json=payload)
    assert response.status_code == 201
    assert response.json()["title"] == "foo"

def test_user_not_found():
    response = requests.get(f"{BASE_URL}/users/9999")
    assert response.status_code == 404 or response.json() == {}
