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
    """
    Fix Applied: Added missing imports (pytest, schemas, api_helpers)
    that were causing the original test to fail.
    """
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
@pytest.mark.parametrize("status", [("available"), ("pending"), ("sold")])
def test_find_by_status_200(status):
    """
    Test: Find Pets by Status
    
    Verifies that the GET /pets/findByStatus endpoint correctly filters
    pets by their status and returns valid responses.
    
    Parameterized to test all valid pet statuses: 'available', 'pending', 'sold'
    
    Validations:
    - Response code is 200 (OK)
    - Each pet's status matches the requested filter
    - Each pet object conforms to the pet schema
    """
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)

    # Validate the response code is 200
    assert response.status_code == 200

    # Validate each pet in the response
    for pet in response.json():
        # Validate the 'status' property matches the expected status
        assert_that(pet["status"], is_(status))

        # Validate the schema for each pet object
        validate(instance=pet, schema=schemas.pet)

'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''
@pytest.mark.parametrize("pet_id", [999, 100, 9999999])
def test_get_by_id_404(pet_id):
    """
    Test: Get Pet by ID - 404 Not Found
    
    Verifies that the GET /pets/{pet_id} endpoint returns a proper 404
    response when requesting a non-existent pet.
    
    Parameterized with edge cases:
    - 999: Standard non-existent ID
    - 100: Boundary test (close to existing IDs)
    - 9999999: Large ID to test upper bounds
    
    Validations:
    - Response code is 404 (Not Found)
    - Error message contains the requested pet ID for debugging clarity
    """
    test_endpoint = f"/pets/{pet_id}"

    response = api_helpers.get_api_data(test_endpoint)

    # Validate the response code is 404
    assert response.status_code == 404

    # Validate the error message contains relevant info
    assert_that(response.json()["message"], contains_string(f"Pet with ID {pet_id} not found"))