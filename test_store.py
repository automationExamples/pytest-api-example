from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

'''
pytest fixture to create a unique order for testing
This fixture creates a new order for a pet and ensures that it can be used in tests without conflicts.
'''
@pytest.fixture
def test_order():
    """
    Create a unique order for the test and ensure cleanup.
    """
    pet_id = 2  # ID 2 exists and is available
    order = {
        "pet_id": pet_id
    }
    resp = api_helpers.post_api_data("/store/order", order)
    print(f"Create response: {resp.status_code} - {resp.text}")
    assert resp.status_code in (200, 201), f"Failed to create order: {resp.status_code} - {resp.text}"
    return {
        "id": resp.json().get("id"),
        "pet_id": order["pet_id"]
    }
'''
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''
def test_patch_order_by_id(test_order):
    endpoint = f"/store/order/{test_order['id']}"
    payload = {"status": "sold"}

    patch_response = api_helpers.patch_api_data(endpoint, payload)
    assert patch_response.status_code == 200

    resp_json = patch_response.json()

    assert "message" in resp_json
    assert_that(resp_json.get("message"), contains_string("Order and pet status updated successfully"))

    # verify GET returns updated status and matches pet schema
    get_response = api_helpers.get_api_data(f"/pets/{test_order['pet_id']}")
    print(f"GET response after PATCH: {get_response.status_code} - {get_response.text}")
    assert get_response.status_code == 200
    order_obj = get_response.json()
    validate(instance=order_obj, schema=schemas.pet)
    assert order_obj.get("status") == "sold"
