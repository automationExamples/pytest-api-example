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
    print('response',response)
    
    print("Full URL:", f"{api_helpers.base_url}{test_endpoint}")
    print("Status Code:", response.status_code)
    
    
    assert response.status_code == 200
    print(response.json())
    validate(instance=response.json(), schema=schemas.pet)

VALID_STATUSES = ["available", "pending", "sold"]

@pytest.mark.parametrize("status", VALID_STATUSES)
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {"status": status}

    response = api_helpers.get_api_data(test_endpoint, params=params)
    
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    pets_list = response.json()
    
    for pet in pets_list:
    
        validate(instance=pet, schema=schemas.pet)
        
        assert pet["status"] == status, f"Expectedd status '{status}', got '{pet['status']}'"

INVALID_PET_IDS = [-1, 999, 123456789]

@pytest.mark.parametrize("pet_id", INVALID_PET_IDS)
def test_get_by_id_404(pet_id):
   
    test_endpoint = f"/pets/{pet_id}"

    response = api_helpers.get_api_data(test_endpoint)

    
    assert response.status_code == 404, f"Expected 404 for pet_id {pet_id}, got {response.status_code}"

    
    try:
        data = response.json()
        assert "error" in data or "message" in data, f"No error/message in response for pet_id {pet_id}"

    except ValueError:
        pass

