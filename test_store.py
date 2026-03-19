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

@pytest.fixture
def create_order():
    """Fixture to create an order for testing"""
    # First, get an available pet
    response = api_helpers.get_api_data("/pets/findByStatus", {"status": "available"})
    available_pets = response.json()
    
    if not available_pets:
        pytest.skip("No available pets to create an order")
    
    pet_id = available_pets[0]['id']
    
    # Create an order
    order_data = {"pet_id": pet_id}
    response = api_helpers.post_api_data("/store/order", order_data)
    
    order = response.json()
    return order

def test_patch_order_by_id(create_order):
    order = create_order
    order_id = order['id']
    
    # Test PATCH request to update order status
    update_data = {"status": "sold"}
    response = api_helpers.patch_api_data(f"/store/order/{order_id}", update_data)
    
    # Validate the response code
    assert_that(response.status_code, is_(200))
    
    # Get response data
    response_data = response.json()
    
    # Validate the response message
    assert_that(response_data['message'], contains_string("Order and pet status updated successfully"))
