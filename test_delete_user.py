
def test_delete_user(api_client):
    response = api_client.delete("/users/2")
    assert response.status_code == 204
