
def test_update_user(api_client):
    payload = {
        "name": "Sonal",
        "job": "Director QE"
    }

    response = api_client.put("/users/2", payload)
    assert response.status_code == 200
    data = response.json()
    assert data["job"] == "Director QE"
