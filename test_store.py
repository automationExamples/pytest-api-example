from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_


# Task 4: Fixture to create unique test data for each run
@pytest.fixture
def available_pet():
    """Create a unique pet that is available for ordering."""
    import random
    pet_id = random.randint(10000, 99999)
    pet_data = {
        "id": pet_id,
        "name": "testpet",
        "type": "dog",
        "status": "available"
    }
    response = api_helpers.post_api_data("/pets/", pet_data)
    assert response.status_code == 201
    return response.json()


'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''
# Task 4: Implemented PATCH order test with order schema validation and response message assertion
def test_patch_order_by_id(available_pet):
    # Place an order for the available pet
    order_data = {"pet_id": available_pet["id"]}
    order_response = api_helpers.post_api_data("/store/order", order_data)
    assert order_response.status_code == 201
    validate(instance=order_response.json(), schema=schemas.order)

    order_id = order_response.json()["id"]

    # PATCH the order status to sold
    patch_data = {"status": "sold"}
    patch_response = api_helpers.patch_api_data(f"/store/order/{order_id}", patch_data)

    assert patch_response.status_code == 200
    assert_that(patch_response.json()["message"], is_("Order and pet status updated successfully"))

# Additional bug: Verifies invalid status returns 400 and does not corrupt the order
def test_patch_invalid_status_does_not_corrupt_order(available_pet):
    # Place an order for the available pet
    order_data = {"pet_id": available_pet["id"]}
    order_response = api_helpers.post_api_data("/store/order", order_data)
    assert order_response.status_code == 201

    order_id = order_response.json()["id"]

    # PATCH with an invalid status
    patch_data = {"status": "invalid"}
    patch_response = api_helpers.patch_api_data(f"/store/order/{order_id}", patch_data)
    assert patch_response.status_code == 400

    # Verify the order can still be updated with a valid status
    patch_data = {"status": "sold"}
    patch_response = api_helpers.patch_api_data(f"/store/order/{order_id}", patch_data)
    assert patch_response.status_code == 200
    assert_that(patch_response.json()["message"], is_("Order and pet status updated successfully"))
