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

    assert response.status_code == 200, (
        f"Expected 200 for GET {endpoint}, got {response.status_code}. Body: {response.text}"
    )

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
   
    assert response.status_code == 200, (
        f"Expected 200 for status={status}, got {response.status_code}. Body: {response.text}"
    )
    pets = response.json()
    assert isinstance(pets, list), f"Expected a list response, got {type(pets)}"

    for item in pets:
        validate(instance=item, schema=schemas.pet)

        actual_status = item.get("status")
        assert actual_status == status, (
            f"Expected status={status}, got {actual_status}. Pet: {item}"
        )


'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''
@pytest.mark.parametrize("pet_id", [-999999, 999999, "invalid"])
def test_get_by_id_404(pet_id):
    
    endpoint = f"/pets/{pet_id}"
    response = api_helpers.get_api_data(endpoint)

    assert response.status_code == 404, (
        f"Expected 404 for GET {endpoint}, got {response.status_code}. Body: {response.text}"
    )