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
def created_order_id():
    """Create a new order and return its order id."""
    # Find an available pet dynamically
    available_pets_response = api_helpers.get_api_data("/pets/findByStatus", {"status": "available"})
    available_pets = available_pets_response.json()

    assert len(available_pets) > 0, "No available pets to create an order"

    # Create an order for the first available pet
    create_order_payload = {
        "pet_id": available_pets[0]['id']
    }
    create_order_response = api_helpers.post_api_data("/store/order", create_order_payload)
    assert create_order_response.status_code == 201
    created_order = create_order_response.json()
    order_id = created_order['id']

    yield order_id

    # Teardown: always reset status after test execution
    api_helpers.patch_api_data(f"/store/order/{order_id}", {"status": "available"})



def test_patch_order_by_id(created_order_id):
    order_id = created_order_id

    # PATCH the order with new status
    patch_order_response = api_helpers.patch_api_data(f"/store/order/{order_id}", {"status": "sold"})

    # Validate response code
    assert patch_order_response.status_code == 200

    # Validate the response message
    patch_response_body = patch_order_response.json()
    assert_that(patch_response_body['message'], is_("Order and pet status updated successfully"))

