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
        Validates:
            - Single pet object matches the expected schema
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
@pytest.mark.parametrize("status", [("available"), ("sold"), ("pending")])
def test_find_by_status_200(status):
    """
    Test that the /pets/findByStatus endpoint returns pets filtered by status.
    
    Validates:
    - Response status code is 200
    - Each pet in the response has the matching status value
    - Each pet object matches the expected schema
    
    Args:
        status: Pet status to filter by ('available', 'sold', or 'pending')
    """
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)
    data = response.json()

    assert response.status_code == 200

    for pet in data:
        assert pet['status'] == status
        validate(instance=pet, schema=schemas.pet)




'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''
@pytest.mark.parametrize("pet_id", [-1, 9999, 5, 1.22, "6", "one","&^%*","null","undefined"])
def test_get_by_id_404(pet_id):
    """
    Test that the /pets/{pet_id} endpoint returns 404 for invalid or non-existent pet IDs.
    
    Validates:
    - Response status code is 404 for various edge cases including negative IDs,
      non-existent IDs, floats, empty strings, and non-numeric values
    
    Args:
        pet_id: Invalid or non-existent pet ID to test
    """
    test_endpoint = f"/pets/{pet_id}"
    
    response = api_helpers.get_api_data(test_endpoint)

    assert_that(response.status_code, is_(404))

