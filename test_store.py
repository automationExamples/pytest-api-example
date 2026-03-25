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

# TODO 2 (Optional): Fixture to POST a fresh order before each test run, ensuring unique test data
@pytest.fixture
def created_order():
    """
    Creates a fresh order against an available pet before each test.
    Uses pet ID 2 (flippy the fish) which starts as 'available'.
    After the test, there is no teardown needed as in-memory state resets on server restart.
    """
    order_endpoint = "/store/order"
    order_payload = {
        "pet_id": 2  # 'flippy' starts as 'available'
    }
    response = api_helpers.post_api_data(order_endpoint, order_payload)

    # Ensure the order was created successfully before running the test
    assert response.status_code == 201, f"Fixture failed to create order: {response.json()}"

    # TODO 2 (Optional): Validate the order response against the Order schema defined in schemas.py
    validate(instance=response.json(), schema=schemas.order)

    return response.json()


# TODO 1: Test the PATCH /store/order/{order_id} endpoint
@pytest.mark.parametrize("new_status", ["sold", "available", "pending"])
def test_patch_order_by_id(created_order, new_status):
    order_id = created_order["id"]
    patch_endpoint = f"/store/order/{order_id}"
    patch_payload = {
        "status": new_status
    }

    response = api_helpers.patch_api_data(patch_endpoint, patch_payload)

    # TODO 3: Validate the response code — PATCH returns 200 on success
    assert response.status_code == 200

    # TODO 4: Validate the response message confirms the update
    response_json = response.json()
    assert_that(response_json["message"], is_("Order and pet status updated successfully"))


def test_patch_order_not_found():
    """
    Validates that patching a non-existent order returns 404.
    """
    fake_order_id = "00000000-0000-0000-0000-000000000000"
    patch_endpoint = f"/store/order/{fake_order_id}"
    patch_payload = {
        "status": "sold"
    }

    response = api_helpers.patch_api_data(patch_endpoint, patch_payload)

    assert response.status_code == 404
