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
    # BUG FIX: schemas.py had "name" typed as "integer" instead of "string" — fixed in schemas.py
    validate(instance=response.json(), schema=schemas.pet)


'''
TODO: Finish this test by...
1) Extending the parameterization to include all available statuses
2) Validate the appropriate response code
3) Validate the 'status' property in the response is equal to the expected status
4) Validate the schema for each object in the response
'''
# TODO 1: Extended parameterization to cover all three valid pet statuses
@pytest.mark.parametrize("status", [("available"), ("pending"), ("sold")])
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)

    # TODO 2: Validate the appropriate response code
    assert response.status_code == 200

    pets = response.json()

    for pet in pets:
        # TODO 3: Validate the 'status' property in the response is equal to the expected status
        assert_that(pet['status'], is_(status))

        # TODO 4: Validate the schema for each object in the response
        validate(instance=pet, schema=schemas.pet)


'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''
# TODO 2: Parameterized with edge cases — large ID, negative ID, and zero (which is a valid pet, kept for contrast)
@pytest.mark.parametrize("pet_id", [
    9999,     # non-existent ID
    -1,       # negative ID (edge case)
    99999999  # very large ID (edge case)
])
def test_get_by_id_404(pet_id):
    # TODO 1: Testing and validating the appropriate 404 response for /pets/{pet_id}
    test_endpoint = f"/pets/{pet_id}"

    response = api_helpers.get_api_data(test_endpoint)

    assert response.status_code == 404
