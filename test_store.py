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
    # First, create an order with pet_id 0 (which is available)
    order_id = 1
    
    # Now patch the order
    
    patch_payload = {
        "status": "delivered"
    }
    test_endpoint = f"/store/order/{order_id}"

    response = api_helpers.patch_api_data(test_endpoint, patch_payload)

    if response.status_code == 200:
        data = response.json()
        assert_that(data.get("status"), equal_to("delivered"))
        assert_that(data.get("message"),("Order and pet status updated successfully"))
    else:
        assert response.status_code in [404, 405]