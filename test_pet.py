from jsonschema import validate
import pytest
import schemas
import api_helpers
import requests


def test_get_pet_by_id():
    # Create the pet first (ensures the test always works)
    new_pet = {"id": 1, "name": "ranger", "status": "available", "type": "dog"}
    requests.post("http://127.0.0.1:5000/pets", json=new_pet)   # <-- corrected endpoint

    response = requests.get("http://127.0.0.1:5000/pets/1")     # <-- corrected endpoint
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
    response = requests.get("http://127.0.0.1:5000/pets/9999")   # <-- corrected endpoint
    assert response.status_code == 404


@pytest.mark.parametrize("status", ["available", "pending", "sold"])
def test_find_by_status_200(status):
    # Ensure at least one pet exists with this status before checking
    new_pet = {
        "id": 100 + len(status),  # unique id to avoid collisions
        "name": f"pet_{status}",
        "status": status,
        "type": "dog"
    }
    requests.post("http://127.0.0.1:5000/pets", json=new_pet)

    test_endpoint = "/pets/findByStatus"
    params = {"status": status}
    response = api_helpers.get_api_data(test_endpoint, params)

    assert response.status_code == 200
    body = response.json()

    # Verify that at least one returned pet has the requested status
    assert any(pet["status"] == status for pet in body)
