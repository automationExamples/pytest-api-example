from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''


def test_patch_order_by_id():
    id = 1
    test_endpoint = f"/store/order/{id}"

    payload = {
        "petStatus": "sold"
    }

    response = api_helpers.patch_api_data(test_endpoint, payload)

    # validate response code
    assert response.status_code == 200

    # validate response message
    assert response["message"] == "Order and pet status updated successfully"

    # validate response structure
    assert "order" in response
    assert "pet" in response["order"]

    pet = response["order"]["pet"]

    # validate pet status was updated
    assert pet["status"] == "sold"

    # validate pet schema using schemas.py
    validate(instance=pet, schema=schemas.pet)
