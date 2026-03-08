
def test_create_user(api_client):
    payload = {
        "name": "Sonal",
        "job": "QA Architect"
    }

    response = api_client.post("/users", payload)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Sonal"
    assert data["job"] == "QA Architect"
