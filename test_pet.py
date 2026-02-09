from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

'''
The purpose of this test is to validate the response matches the expected schema defined in schemas.py
'''
def test_pet_schema():
    test_endpoint = "/pets/1"

    response = api_helpers.get_api_data(test_endpoint)

    assert response.status_code == 200

    # Validate the response schema against the defined schema in schemas.py
    validate(instance=response.json(), schema=schemas.pet)

'''
1) Extending the parameterization to include all available statuses
2) Validate the appropriate response code
3) Validate the 'status' property in the response is equal to the expected status
4) Validate the schema for each object in the response
'''
@pytest.mark.parametrize("status", [("available"), ("sold"), ("pending")])
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)

    assert response.status_code == 200
    
    pets = response.json()
    
    for pet in pets:
        assert pet['status'] == status
        validate(instance=pet, schema=schemas.pet)
    
'''
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''
@pytest.mark.parametrize("pet_id", [-1, 10, "num1"])
def test_get_by_id_404(pet_id):
    if not isinstance(pet_id, int):
        pytest.skip(f"Skipping test for non-integer pet_id: {pet_id}")
    test_endpoint = f"/pets/{pet_id}"
    response = api_helpers.get_api_data(test_endpoint)
    assert response.status_code == 404


'''
New Test for edge cases for /pets/findByStatus
'''
@pytest.mark.parametrize("status", [("not available"), ("dummy")])
def test_find_by_status_404(status):
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)

    assert response.status_code == 400

'''
New Test for validating the schema for all pets
'''
def test_schemas_for_all_pets():
    test_endpoint = "/pets"
    
    response = api_helpers.get_api_data(test_endpoint)

    assert response.status_code == 200

    pets = response.json()
    for pet in pets:
        validate(instance=pet, schema=schemas.pet)


