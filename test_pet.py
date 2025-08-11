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
    pet_data = response.json()
    validate(instance=pet_data, schema=schemas.pet)

@pytest.mark.parametrize("status", ["available", "sold", "pending"])
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)
    assert response.status_code == 200
    pet_list = response.json()
    for pet in pet_list:
        assert pet["status"] == status

def test_get_by_id_404():
    test_endpoint = "/pets/5"

    response = api_helpers.get_api_data(test_endpoint)

    assert response.status_code == 404
    assert str(5) in response.json()["message"] 


    