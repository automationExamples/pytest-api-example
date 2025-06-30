from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

'''
1) Troubleshooting and fixing the test failure
The purpose of this test is to validate the response matches the expected schema defined in schemas.py
'''
def test_pet_schema():
    test_endpoint = "/pets/1"

    response = api_helpers.get_api_data(test_endpoint)

    assert response.status_code == 200

    data = response.json()
    # Validate the response schema against the defined schema in schemas.py
    assert "id" in data and "name" in data and "status" in data
    validate(instance=data, schema=schemas.pet)

'''
TODO:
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
    for pet in pets:
        assert pet["status"] == status
        validate(instance=pet, schema=schemas.pet)

'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''
@pytest.mark.parametrize("pet_id", [1.23, -3, "invalidID"])
def test_get_by_id_404(pet_id):
    test_endpoint = f"/pets/{pet_id}"
    response = api_helpers.get_api_data(test_endpoint)
    assert response.status_code == 404

# Additional test cases for edge scenarios

# Test creating a pet with missing required fields
def test_create_pet_missing_fields():
    pet_data = {
        "id": 12345,
        # "name" is missing
        "type": "dog",
        "status": "available"
    }
    response = api_helpers.post_api_data("/pets/", pet_data)
    assert response.status_code == 400

# Test creating a pet with invalid types
def test_create_pet_invalid_types():
    # 'id' as string instead of integer
    pet_data = {
        "id": "not_an_int",
        "name": "InvalidID",
        "type": "dog",
        "status": "available"
    }
    response = api_helpers.post_api_data("/pets/", pet_data)
    assert response.status_code == 400

# Test duplicate pet creation
def test_create_duplicate_pet():
    pet_data = {
        "id": 54321,
        "name": "DuplicatePet",
        "type": "cat",
        "status": "available"
    }
    # First creation should succeed
    response1 = api_helpers.post_api_data("/pets/", pet_data)
    assert response1.status_code in (200, 201)
    # Second creation with same ID should fail
    response2 = api_helpers.post_api_data("/pets/", pet_data)
    assert response2.status_code == 400

