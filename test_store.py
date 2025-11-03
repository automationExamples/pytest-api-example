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

    post_endpoint = f"/store/order/"

    post_response = api_helpers.post_api_data(endpoint=post_endpoint, data={
        "pet_id": 0
    })

    patch_endpoint = "/store/order/0"
    patch_response = api_helpers.patch_api_data(endpoint=patch_endpoint, data={
        "status": "available",
        "id": 0
    })

    assert patch_response.message == "Order and pet status updated successfully"
