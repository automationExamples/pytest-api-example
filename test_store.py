from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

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
    """Fixture to create an order for testing using an available pet"""
    # Try pet IDs 0, 2, 3, 4 (which start as available)
    for pet_id in [0, 2, 3, 4]:
        order_data = {"pet_id": pet_id}
        order_response = api_helpers.post_api_data("/store/order", order_data)
        response_data = order_response.json()
        
        # If order created successfully, return it
        if 'id' in response_data:
            yield response_data
            # Cleanup: restore pet status to available after test
            api_helpers.patch_api_data(f"/store/order/{response_data['id']}", {"status": "available"})
            return
    
    # If we get here, no pets were available
    raise AssertionError("No available pets found to create an order")


@pytest.mark.parametrize("new_status", ["sold", "pending", "available"])
def test_patch_order_by_id(create_order, new_status):
    order = create_order
    order_id = order['id']
    
    # PATCH request to update order status
    update_data = {"status": new_status}
    response = api_helpers.patch_api_data(f"/store/order/{order_id}", update_data)
    
    # Validate response code
    assert response.status_code == 200
    
    # Validate response message
    response_data = response.json()
    assert_that(response_data['message'], contains_string("Order and pet status updated successfully"))
    
    # Validate the order was updated by fetching the pet
    pet_response = api_helpers.get_api_data(f"/pets/{order['pet_id']}")
    updated_pet = pet_response.json()
    assert updated_pet['status'] == new_status
    validate(instance=updated_pet, schema=schemas.pet)
