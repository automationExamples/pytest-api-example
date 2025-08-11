from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

def test_pet_schema():
    test_endpoint = "/pets/1"

    response = api_helpers.get_api_data(test_endpoint)

    assert response.status_code == 200

    # Validate the response schema against the defined schema in schemas.py
    validate(instance=response.json(), schema=schemas.pet)

@pytest.mark.parametrize("status", ['available', 'sold', 'pending'])
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)
    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"
    if len(response.json()) > 0:
        validate(instance=response.json()[0], schema=schemas.pet)

@pytest.mark.parametrize("id", [10,15,25])
def test_get_by_id_404(id):
    
    test_endpoint = f"/pets/{id}"

    response = api_helpers.get_api_data(test_endpoint)

    assert response.status_code == 404
    