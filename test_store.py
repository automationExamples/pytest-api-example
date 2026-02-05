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
    # First, post an order to patch
    endpoint = "/store/order"

    order_data = {
        "pet_id": 0
    }

    response = api_helpers.post_api_data(endpoint, order_data)
    assert response.status_code in (200, 201, 202), f"Unexpected status code: {response.status_code}"
    
    data = response.json()
    validate(instance=data, schema=schemas.order)
    
    # Now, patch the created order
    order_id = data.get("id")
    endpoint = f"/store/order/{order_id}"
    patch_data = {
        "status": "sold"
    }
    patch_response = api_helpers.patch_api_data(endpoint, patch_data)

    # Assert the response status code and content 
    assert patch_response.status_code == 200, f"Unexpected status code: {patch_response.status_code}"

    body = patch_response.json()
    assert body == {"message": "Order and pet status updated successfully"}
    


