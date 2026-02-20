from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

'''
Validate that a single pet response matches the expected schema.
'''
def test_pet_schema():
    test_endpoint = "/pets/1"

    response = api_helpers.get_api_data(test_endpoint)

    assert response.status_code == 200

    # Validate the response schema against the defined schema in schemas.py
    validate(instance=response.json(), schema=schemas.pet)


'''
Validate:
1) All valid statuses
2) Correct 200 response
3) Each returned pet has matching status
4) Each object matches schema
'''
@pytest.mark.parametrize("status", ["available", "pending", "sold"])
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)

    # Validate response code
    assert response.status_code == 200

    response_json = response.json()

    # Ensure response is a list
    assert isinstance(response_json, list)

    for pet in response_json:
        # Validate each pet matches requested status
        assert pet["status"] == status

        # Validate schema for each object
        validate(instance=pet, schema=schemas.pet)


'''
Validate:
1) Invalid pet IDs return 404
2) Edge case parameterization
'''
@pytest.mark.parametrize("invalid_id", [-1, 9999, 999999])
def test_get_by_id_404(invalid_id):
    test_endpoint = f"/pets/{invalid_id}"

    response = api_helpers.get_api_data(test_endpoint)

    assert response.status_code == 404