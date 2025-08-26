import requests
from jsonschema import validate
import pytest
import schemas
import api_helpers

def test_get_pet_by_id():
    # GET /pets/1 (already exists in app.py data: ranger)
    response = requests.get("http://127.0.0.1:5000/pets/1")
    assert response.status_code == 200
    body = response.json()
    assert body["id"] == 1
    assert body["name"] == "ranger"

def test_pet_schema():
    test_endpoint = "/pets/1"
    response = api_helpers.get_api_data(test_endpoint)
    assert response.status_code == 200
    validate(instance=response.json(), schema=schemas.pet)

def test_get_by_id_404():
    response = requests.get("http://127.0.0.1:5000/pets/9999")
    assert response.status_code == 404

@pytest.mark.parametrize("status", ["available", "pending", "sold"])
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {"status": status}
    response = api_helpers.get_api_data(test_endpoint, params)

    assert response.status_code == 200
    body = response.json()

    # Verify that each pet returned has the correct status
    assert all(pet["status"] == status for pet in body) or body == []
