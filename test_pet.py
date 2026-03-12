from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string

'''
TODO: Finish this test by...
1) Troubleshooting and fixing the test failure
The purpose of this test is to validate the response matches the expected schema defined in schemas.py
'''
def test_pet_schema():
    list_response = api_helpers.get_api_data("/pets/")

    assert list_response.status_code == 200, "Expected 200 response from GET /pets/"

    pets = list_response.json()
    assert pets, "Expected GET /pets/ to return at least one pet"

    pet_id = pets[0]["id"]
    test_endpoint = f"/pets/{pet_id}"

    response = api_helpers.get_api_data(test_endpoint)

    assert response.status_code == 200, f"Expected 200 response from GET {test_endpoint}"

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

    assert response.status_code == 200, f"Expected 200 response from GET {test_endpoint} for status={status}"

    pets = response.json()
    assert isinstance(pets, list), f"Expected list response from GET {test_endpoint}"

    for pet in pets:
        validate(instance=pet, schema=schemas.pet)
        assert pet["status"] == status, f"Expected pet {pet['id']} to have status={status}"

'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''
@pytest.mark.parametrize("pet_id", [9999, 2147483647])
def test_get_by_id_404(pet_id):
    response = api_helpers.get_api_data(f"/pets/{pet_id}")

    assert response.status_code == 404, f"Expected 404 response from GET /pets/{pet_id}"
    assert_that(
        response.text.lower(),
        contains_string("not found"),
        f"Expected not found message for pet_id={pet_id}",
    )
