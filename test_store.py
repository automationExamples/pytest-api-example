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
     # Create a new order for testing
     # Step 1: Create a new order
    post_endpoint = "/store/order"
    post_data = {"pet_id": 0}  # sample payload
    post_response = api_helpers.post_api_data(post_endpoint, post_data)
    assert post_response.status_code == 201
    order_id = post_response.json()['id']

    validate(instance=post_response.json(), schema=schemas.order)
    # Step 2: PATCH to update order status
    patch_endpoint = f"/store/order/{order_id}"
    patch_data = {"status": "sold"}  # sample payload
    patch_response = api_helpers.patch_api_data(patch_endpoint, patch_data)

    # Step 3: Validate response
    assert patch_response.status_code == 200
    assert_that(patch_response.json()['message'], contains_string("Order and pet status updated successfully"))