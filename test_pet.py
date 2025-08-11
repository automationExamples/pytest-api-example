from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

# Changed to port 5001 to avoid 403 error from AirTunes 
# Updated schemas.py changing type of name from integer to string
def test_pet_schema():
    test_endpoint = "/pets/1"

    response = api_helpers.get_api_data(test_endpoint)

    assert response.status_code == 200

    # Validate the response schema against the defined schema in schemas.py
    validate(instance=response.json(), schema=schemas.pet)

# Added pending and sold statuses to the parameterization
# Added assert to validate the response code
# Used pets_list to store response.json()
# Iterated through pets_list to validate each pet's status and schema
@pytest.mark.parametrize("status", ["available", "pending", "sold"])
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)
    # TODO...
    assert response.status_code == 200
    
    pets_list = response.json()
    
    for pet in pets_list:
        assert_that(pet['status'], is_(status))
        validate(instance=pet, schema=schemas.pet)
    

# Added parameterization for multiple edge case pet IDs
# Added assert to validate the response code
# Added try-except block to handle JSON parsing
@pytest.mark.parametrize("pet_id", [999999, -1, "@$!%&", "abc"])
def test_get_by_id_404(pet_id):
 
    test_endpoint = f"/pets/{pet_id}"
    response = api_helpers.get_api_data(test_endpoint)

    assert response.status_code == 404

    expected_message = f"Pet with ID {pet_id} not found."

    try:
        body = response.json()
        assert 'message' in body
        assert_that(body['message'], contains_string(expected_message))
    except Exception:
        text = (getattr(response, "text", "") or "").lower()
        assert "not found" in text