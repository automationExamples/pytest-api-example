from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, equal_to, is_

'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
3) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
4) Validate the response codes and values
5) Validate the response message "Order and pet status updated successfully"
'''


@pytest.fixture
def new_order():
    """
    Fixture: Creates a fresh order before each test, then resets pet status after.

    Uses pytest's yield fixture pattern so teardown runs after every test,
    patching the order back to 'available'. This means the next test's fixture
    will always find a pet free to order again, regardless of what the test did.

    NOTE: The Flask app uses in-memory storage so pet statuses persist across
    tests. The yield + teardown patch solves this cleanly without needing a
    database reset.
    """
    post_endpoint = "/store/order"

    # Try each pet in order until we find one that is available
    order_data = None
    for pet_id in [0, 1, 2]:
        response = api_helpers.post_api_data(post_endpoint, {"pet_id": pet_id})
        if response.status_code == 201:
            order_data = response.json()
            break

    assert order_data is not None, "Fixture could not create an order - no pets available"

    # Validate the created order matches the Order schema from schemas.py
    validate(instance=order_data, schema=schemas.order)

    # Yield order data to the test
    yield order_data

    # --- Teardown: reset the pet back to 'available' after each test ---
    order_id = order_data["id"]
    api_helpers.patch_api_data(f"/store/order/{order_id}", {"status": "available"})


def test_patch_order_by_id(new_order):
    """
    Happy-path: PATCH an existing order to status 'sold' and confirm:
      - HTTP 200 is returned
      - Response body contains the expected success message
    """
    order_id = new_order["id"]
    patch_endpoint = f"/store/order/{order_id}"
    payload = {"status": "sold"}

    response = api_helpers.patch_api_data(patch_endpoint, payload)

    assert_that(response.status_code, is_(200))
    assert_that(
        response.json()["message"],
        equal_to("Order and pet status updated successfully")
    )


def test_patch_order_status_pending(new_order):
    """
    Verify that patching an order to 'pending' returns 200 with the success message.
    """
    order_id = new_order["id"]
    patch_endpoint = f"/store/order/{order_id}"
    payload = {"status": "pending"}

    response = api_helpers.patch_api_data(patch_endpoint, payload)

    assert_that(response.status_code, is_(200))
    assert_that(
        response.json()["message"],
        equal_to("Order and pet status updated successfully")
    )


def test_patch_order_status_available(new_order):
    """
    Verify that patching an order back to 'available' returns 200.
    This also exercises the reverse flow (e.g. cancelling an order).
    """
    order_id = new_order["id"]
    patch_endpoint = f"/store/order/{order_id}"
    payload = {"status": "available"}

    response = api_helpers.patch_api_data(patch_endpoint, payload)

    assert_that(response.status_code, is_(200))
    assert_that(
        response.json()["message"],
        equal_to("Order and pet status updated successfully")
    )


def test_patch_order_not_found():
    """
    Edge case: PATCHing a non-existent order_id should return 404.
    """
    patch_endpoint = "/store/order/non-existent-order-id"
    payload = {"status": "sold"}

    response = api_helpers.patch_api_data(patch_endpoint, payload)

    assert_that(response.status_code, is_(404))
