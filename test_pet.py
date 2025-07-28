import json
from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, equal_to, has_key, is_

'''
TODO: Finish this test by...
1) Troubleshooting and fixing the test failure
The purpose of this test is to validate the response matches the expected schema defined in schemas.py
'''
def test_pet_schema():
    test_endpoint = "/pets/1"

    response = api_helpers.get_api_data(test_endpoint)

    assert response.status_code == 200

    if response.text:
        try:
            response_json = response.json()
            # Validate the response schema against the defined schema in schemas.py
            validate(instance=response_json, schema=schemas.pet_schema)  
        except json.JSONDecodeError:
            print("Response is not valid JSON")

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
    print("URL:", response.url)
    print("Status code:", response.status_code)
    print("Response text:", response.text)
    assert response.status_code == 200

    # Parse JSON response
    pets = response.json()

    # 3) Validate the 'status' property in the response is equal to the expected status
    for pet in pets:
        assert_that(pet, has_key("status"))
        assert_that(pet["status"], equal_to(status))
        validate(instance=pet, schema=schemas.pet_schema)

'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''
@pytest.mark.parametrize("pet_id, code", [
    (-3, 404),         # negative
    (49999, 404),      # large positive
    (999999999, 404),  # very large
    ("abc", 404),     # string
    (5.5, 404),        # float
    ("!@#", 404),     # special characters
    (None, 404),       # NoneType
])
def test_get_by_id_404(pet_id, code):
    test_endpoint = f"/pets/{pet_id}"
    response = api_helpers.get_api_data(test_endpoint)
    print(f"URL: {response.url}")
    print(f"Status code: {response.status_code}")
    print(f"Response text: {response.text}")
    print(f"Response headers: {response.headers}")
    assert response.status_code == code
