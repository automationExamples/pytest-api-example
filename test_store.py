from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_


@pytest.fixture
def create_order():
    """
    Fixture to create a unique order for each test run.
    First, creates a new pet (to ensure it's 'available'), then places an order for it.
    Returns the order data and the pet data.
    """
    # Create a new pet with a unique ID to avoid conflicts
    import time
    pet_id = int(time.time() * 1000) % 100000  # Generate a semi-unique ID

    new_pet = {
        "id": pet_id,
        "name": "test_pet",
        "type": "dog",
        "status": "available"
    }
    pet_response = api_helpers.post_api_data("/pets/", new_pet)
    assert pet_response.status_code == 201, f"Failed to create pet: {pet_response.text}"

    # Place an order for this pet
    order_data = {
        "pet_id": pet_id
    }
    order_response = api_helpers.post_api_data("/store/order", order_data)
    assert order_response.status_code == 201, f"Failed to create order: {order_response.text}"

    order = order_response.json()
    return order, new_pet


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
    order, pet = create_order
    order_id = order["id"]

    # Send PATCH request to update the order status
    update_data = {
        "status": new_status
    }
    response = api_helpers.patch_api_data(f"/store/order/{order_id}", update_data)

    # Validate the response code is 200
    assert_that(response.status_code, is_(200))

    # Validate the response message
    response_data = response.json()
    assert_that(response_data["message"], is_("Order and pet status updated successfully"))

    # Validate the response schema
    validate(instance=response_data, schema=schemas.patch_order_response)


def test_patch_order_not_found():
    """Test that patching a non-existent order returns 404"""
    update_data = {
        "status": "sold"
    }
    response = api_helpers.patch_api_data("/store/order/non-existent-id", update_data)

    # Validate the 404 response code
    assert_that(response.status_code, is_(404))


def test_patch_order_invalid_status(create_order):
    """Test that patching with an invalid status returns 400"""
    order, pet = create_order
    order_id = order["id"]

    update_data = {
        "status": "invalid_status"
    }
    response = api_helpers.patch_api_data(f"/store/order/{order_id}", update_data)

    # Validate the 400 response code for invalid status
    assert_that(response.status_code, is_(400))
