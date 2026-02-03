from jsonschema import validate
import pytest
import requests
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

    assert response.status_code == 200, f"Expected status code 200, but got {response.status_code}. Response: {response.text}"

    # Validate the response schema against the defined schema in schemas.py
    validate(instance=response.json(), schema=schemas.pet)

'''
TODO: Finish this test by...
1) Extending the parameterization to include all available statuses
2) Validate the appropriate response code
3) Validate the 'status' property in the response is equal to the expected status
4) Validate the schema for each object in the response
'''
@pytest.mark.parametrize("status", ["available", "sold", "pending"])
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)
    
    # Validate the appropriate response code
    assert response.status_code == 200, f"Expected status code 200, but got {response.status_code}. Response: {response.text}"
    
    # Get the response data
    pets = response.json()
    
    # Validate the 'status' property in the response is equal to the expected status
    for pet in pets:
        assert pet['status'] == status, f"Expected status '{status}', but got '{pet['status']}'"
    
    # Validate the schema for each object in the response
    for pet in pets:
        validate(instance=pet, schema=schemas.pet)

'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''
@pytest.mark.parametrize("pet_id", [999, -1, 1000])
def test_get_by_id_404(pet_id):
    test_endpoint = f"/pets/{pet_id}"
    
    response = api_helpers.get_api_data(test_endpoint)
    
    # Validate the appropriate 404 response
    assert response.status_code == 404, f"Expected status code 404, but got {response.status_code}. Response: {response.text}"
    
    # Validate the error message - handle both JSON and HTML responses
    try:
        response_data = response.json()
        assert 'message' in response_data, "Response should contain a 'message' field"
        assert_that(response_data['message'], contains_string("not found"))
    except (ValueError, requests.exceptions.JSONDecodeError):
        # If response is HTML (like Flask's default 404), just verify status code
        # This can happen with invalid route parameters like negative numbers
        assert_that(response.text, contains_string("Not Found"))