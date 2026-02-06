from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

'''
Fixture to create a test order for PATCH testing
Tries multiple pets to find one that is available
'''
@pytest.fixture
def test_order():
    # Try pet_id 0 first (snowball - should be available)
    # If not available, try pet_id 2 (flippy)
    for pet_id in [0, 2]:
        order_data = {
            "pet_id": pet_id
        }
        response = api_helpers.post_api_data("/store/order", order_data)
        # Check if the order was created successfully (has 'id' field, not an error message)
        order = response.json()
        if 'id' in order:
            return order

    # If we get here, no pets were available
    pytest.fail("No available pets to create an order")

'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''
def test_patch_order_by_id(test_order):
    order_id = test_order['id']

    # Update order status to 'sold'
    update_data = {
        "status": "sold"
    }

    response = api_helpers.patch_api_data(f"/store/order/{order_id}", update_data)

    # Validate the response code is 200
    assert response.status_code == 200

    # Validate the response message
    response_json = response.json()
    assert_that(response_json['message'], contains_string('Order and pet status updated successfully'))

    # Validate the order schema
    validate(instance=test_order, schema=schemas.order)
