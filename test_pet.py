from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

'''
TODO: Finish this test by...
1) Troubleshooting and fixing the test failure
The purpose of this test is to validate the response matches the expected schema defined in schemas.py
'''
def test_pet_schema():
    test_endpoint = "/pets/1"

    response = api_helpers.get_api_data(test_endpoint)

    assert response.status_code == 200

    # Validate the response schema against the defined schema in schemas.py
    validate(instance=response.json(), schema=schemas.pet)

'''
TODO: Finish this test by...
1) Extending the parameterization to include all available statuses
2) Validate the appropriate response code
3) Validate the 'status' property in the response is equal to the expected status
4) Validate the schema for each object in the response
'''
@pytest.mark.parametrize("status", ["available", "pending", "sold"])
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)
    # TODO...
    
    # Validate response code
    assert response.status_code == 200

    body = response.json()
    assert isinstance(body, list)

    # Validate each object in response
    for pet in body:
        assert pet["status"] == status
        validate(instance=pet, schema=schemas.pet)

'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''
@pytest.mark.parametrize("pet_id, expected_status, expected_message", [
    (-1, 404, "Not Found"),  # negative ID returns HTML 404
    (0, 200, None),          # ID 0 exists in API
    (999999, 404, "Pet with ID 999999 not found")  # API returns JSON error
])
def test_get_by_id_404(pet_id, expected_status, expected_message):
    test_endpoint = f"/pets/{pet_id}"
    response = api_helpers.get_api_data(test_endpoint)

    # Check HTTP status code
    assert response.status_code == expected_status, f"Unexpected status for pet_id={pet_id}: {response.text}"

    # Validate response message only if expected
    if expected_message:
        assert expected_message in response.text