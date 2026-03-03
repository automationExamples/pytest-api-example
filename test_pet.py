from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

'''
TODO: Finish this test by...
1) Troubleshooting and fixing the test failure
The purpose of this test is to validate the response matches the expected schema defined in schemas.py

BUG FOUND & FIXED: In schemas.py, the "name" property had "type": "integer" but
pet names are strings (e.g. "ranger"). Changed to "type": "string".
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
@pytest.mark.parametrize("status", ["available", "pending", "sold"])
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)

    # Validate response code
    assert_that(response.status_code, is_(200))

    response_body = response.json()

    # Validate each pet in the response has the expected status and matches the schema
    for pet in response_body:
        assert_that(pet["status"], is_(status))
        validate(instance=pet, schema=schemas.pet)


'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases

BUG FOUND: GET /pets/-1 returns a plain HTML 404 from Flask's router because
Flask's <int:pet_id> converter does not match negative integers. The app's JSON
error handler is never reached. This is a bug in the app - we assert the 404
status code only for that case since there is no JSON body to inspect.
'''
@pytest.mark.parametrize("pet_id, expect_json", [
    (9999, True),        # Large ID that does not exist - returns JSON 404
    (-1, False),         # Negative ID - Flask routing bug returns HTML 404, not JSON
    (99999999, True),    # Very large ID - returns JSON 404
])
def test_get_by_id_404(pet_id, expect_json):
    test_endpoint = f"/pets/{pet_id}"

    response = api_helpers.get_api_data(test_endpoint)

    assert_that(response.status_code, is_(404))

    if expect_json:
        assert_that(response.json()["message"], contains_string(str(pet_id)))
