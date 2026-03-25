from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

@pytest.fixture
def create_order():
    """Fixture to create a test order and return the order ID"""
    # Find an available pet dynamically
    response = api_helpers.get_api_data("/pets/findByStatus", {"status": "available"})
    available_pets = response.json()

    assert len(available_pets) > 0, "No available pets to create an order"

    # Create an order for the first available pet
    order_data = {
        "pet_id": available_pets[0]['id']
    }
    response = api_helpers.post_api_data("/store/order", order_data)
    assert response.status_code == 201
    order = response.json()
    return order['id']

'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''
@pytest.mark.parametrize("new_status", ["sold", "available", "pending"])
def test_patch_order_by_id(create_order, new_status):
    order_id = create_order

    # PATCH the order with new status
    update_data = {
        "status": new_status
    }
    response = api_helpers.patch_api_data(f"/store/order/{order_id}", update_data)

    # Validate response code
    assert response.status_code == 200

    # Validate the response message
    response_data = response.json()
    assert_that(response_data['message'], is_("Order and pet status updated successfully"))