from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

'''
Fixture: Creates a new pet and places an order for it.
Returns the order_id so each test run has unique test data.
'''
@pytest.fixture
def create_order():
    # Create a new pet with a unique ID that is available
    pet_data = {
        "id": 9999,
        "name": "testpet",
        "type": "dog",
        "status": "available"
    }
    api_helpers.post_api_data("/pets/", pet_data)

    # Place an order for the pet
    order_data = {
        "pet_id": pet_data["id"]
    }
    response = api_helpers.post_api_data("/store/order", order_data)
    assert_that(response.status_code, is_(201))

    order = response.json()
    validate(instance=order, schema=schemas.order)

    return order["id"]


'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''
def test_patch_order_by_id(create_order):
    order_id = create_order
    test_endpoint = f"/store/order/{order_id}"

    patch_data = {
        "status": "sold"
    }

    response = api_helpers.patch_api_data(test_endpoint, patch_data)

    assert_that(response.status_code, is_(200))

    response_data = response.json()
    assert_that(response_data["message"], is_("Order and pet status updated successfully"))


def test_patch_order_not_found():
    test_endpoint = "/store/order/non-existent-order-id"
    patch_data = {
        "status": "sold"
    }

    response = api_helpers.patch_api_data(test_endpoint, patch_data)

    assert_that(response.status_code, is_(404))
