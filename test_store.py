from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_
import uuid

'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
3) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
4) Validate the response codes and values
5) Validate the response message "Order and pet status updated successfully"
'''

@pytest.fixture
def create_order():
    """Fixture to create an order for testing PATCH endpoint"""
    # Create a new pet with a unique ID to ensure it's available
    unique_id = hash(uuid.uuid4()) % 100
    pet_data = {
        "id": unique_id,
        "name": "test_pet",
        "type": "dog",
        "status": "available"
    }
    response = api_helpers.post_api_data("/pets", pet_data)
    assert response.status_code == 201, f"Failed to create pet: {response.status_code} {response.text}"
    # Now create an order with the test pet
    order_data = {
        "pet_id": unique_id
    }
    response = api_helpers.post_api_data("/store/order", order_data)
    assert response.status_code == 201, f"Failed to create order: {response.status_code} {response.text}"
    order = response.json()
    
    # Validate the order schema
    validate(instance=order, schema=schemas.order)
    
    return order


@pytest.mark.parametrize("new_status", ["pending", "sold", "available"])
def test_patch_order_by_id(create_order, new_status):
    order = create_order
    order_id = order['id']
    
    # Update the order status
    update_data = {
        "status": new_status
    }
    response = api_helpers.patch_api_data(f"/store/order/{order_id}", update_data)
    
    # Validate the response code
    assert response.status_code == 200
    
    # Validate the response message
    response_data = response.json()
    assert_that(response_data['message'], contains_string("Order and pet status updated successfully"))
