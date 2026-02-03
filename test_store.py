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
    # Create an order using an available pet (pet_id 0 or 2)
    order_data = {
        "pet_id": 0
    }
    response = api_helpers.post_api_data("/store/order", order_data)
    assert response.status_code == 201, f"Failed to create order: {response.text}"
    order = response.json()
    return order['id']

def test_patch_order_by_id(create_order):
    order_id = create_order
    test_endpoint = f"/store/order/{order_id}"
    
    # Test updating order status to 'sold'
    update_data = {
        "status": "sold"
    }
    
    response = api_helpers.patch_api_data(test_endpoint, update_data)
    
    # Validate the response code
    assert response.status_code == 200, f"Expected status code 200, but got {response.status_code}. Response: {response.text}"
    
    # Validate the response message
    response_data = response.json()
    assert 'message' in response_data, "Response should contain a 'message' field"
    assert_that(response_data['message'], is_("Order and pet status updated successfully"))
    
    # Verify the pet status was updated
    pet_response = api_helpers.get_api_data("/pets/0")
    assert pet_response.status_code == 200
    pet = pet_response.json()
    assert pet['status'] == 'sold', f"Expected pet status to be 'sold', but got '{pet['status']}'"
