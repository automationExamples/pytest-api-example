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
# @pytest.mark.parametrize("status", [("available")])

# 1. Included all the statuses
@pytest.mark.parametrize("status", ["available", "sold", "pending"])
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)
    # TODO...
    
    # 2. Validating appropriate response code which is 200
    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list), f"Expected list, got {type(data)}: {data}"

    # 3. Validaing each object's status matches the expected status
    for pet in data:
        assert pet.get("status") == status, f"Expected status={status}, got {pet.get('status')} in {pet}"

        # 4. Validating the schema for each object in the response
        validate(instance=pet, schema=schemas.pet)

'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''
# 2. Any pet_id not in {0,1,2} should return 404
@pytest.mark.parametrize("pet_id", [3, 10**100])
def test_get_by_id_404(pet_id):
    # TODO...
    test_endpoint = f"/pets/{pet_id}"

    response = api_helpers.get_api_data(test_endpoint)

    assert response.status_code == 404

    # Optional: check error message contains something meaningful
    # (Flask-RESTX usually returns JSON with "message")
    body = response.json()
    assert "message" in body
    assert_that(body["message"], contains_string("not found"))