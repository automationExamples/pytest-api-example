from jsonschema import validate
import pytest
import schemas
import json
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

     # Check response keys exist
    data = response.json()
    for key in ["id", "name", "status", "type"]:
        assert key in data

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

    assert response.status_code == 200

    pets = response.json()
    # Check each pet
    for pet in pets:
        assert pet["status"] == status
        validate(instance=pet, schema=schemas.pet)

'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''
@pytest.mark.parametrize("invalid_id", [-1, 99999])
def test_get_by_id_404(invalid_id):
    test_endpoint = f"/pets/{invalid_id}"
    response = api_helpers.get_api_data(test_endpoint)

    assert response.status_code == 404
    # Handle JSON response with "message"
    try:
        data = response.json()
        assert "message" in data
        assert f"Pet with ID {invalid_id} not found" in data["message"]
    except json.decoder.JSONDecodeError:
        # Handle HTML response for endpoints that return HTML 404
        assert "<h1>Not Found</h1>" in response.text