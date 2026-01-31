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

    # First create order (POST)
    post_endpoint = "/store/order"

    data = {"pet_id": 0}

    post_response = api_helpers.post_api_data(post_endpoint, data)

    assert post_response.status_code == 201

    # Second get order_id from POST response
    order_id = post_response.json()['id']

    # Third update the order (PATCH)
    test_endpoint = f"/store/order/{order_id}"

    data = {"status": "sold"}

    response = api_helpers.patch_api_data(test_endpoint, data)

    assert response.status_code == 200

    assert response.json()['message'] == "Order and pet status updated successfully"

