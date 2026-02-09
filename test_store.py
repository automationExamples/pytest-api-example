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
    #Create a new order (you can use the POST endpoint for this)
    new_order_data = {
        "pet_id": 0,  # use a pet that is available (id 0)
        "quantity": 1,
        "status": "pending"
    }
    post_response = api_helpers.post_api_data('/store/order', new_order_data)
    assert_that(post_response.status_code, is_(201))
    created_order = post_response.json()
    order_id = created_order['id']
    # Validate created order schema
    validate(instance=created_order, schema=schemas.order)

    #Update the order status using PATCH
    update_data = {
        "status": "sold"
    }
    patch_response = api_helpers.patch_api_data(f'/store/order/{order_id}', update_data)
    
    #Validate the response
    assert_that(patch_response.status_code, is_(200))
    response_json = patch_response.json()
    assert_that(response_json['message'], contains_string("Order and pet status updated successfully"))
