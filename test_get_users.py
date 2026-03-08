
def test_get_users(api_client):
    response = api_client.get("/users?page=2")
    assert response.status_code == 200
    data = response.json()
    assert "data" in data
    assert len(data["data"]) > 0
