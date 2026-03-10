from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_
import random

'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''
@pytest.fixture
def new_order():
    """Create a unique pet and place an order for each test run."""
    pet_id = random.randint(10000, 99999)
    pet_data = {"id": pet_id, "name": f"testpet_{pet_id}", "type": "cat", "status": "available"}
    api_helpers.post_api_data("/pets/", pet_data)

    order_response = api_helpers.post_api_data("/store/order", {"pet_id": pet_id})
    assert order_response.status_code == 201
    validate(instance=order_response.json(), schema=schemas.order)
    return order_response.json()

@pytest.mark.parametrize("status", ["sold", "pending", "available"])
def test_patch_order_by_id(new_order, status):
    order_id = new_order["id"]
    patch_data = {"status": status}
    response = api_helpers.patch_api_data(f"/store/order/{order_id}", patch_data)
    assert response.status_code == 200
    patch_resp = response.json()
    validate(instance=patch_resp, schema=schemas.order_patch_response)
    assert "Order and pet status updated successfully" in patch_resp.get("message", "")

# Test PATCH with invalid order_id (404)
@pytest.mark.parametrize("order_id", ["nonexistent", "", "12345"])
def test_patch_order_404(order_id):
    patch_data = {"status": "sold"}
    response = api_helpers.patch_api_data(f"/store/order/{order_id}", patch_data)
    assert response.status_code == 404
    if order_id == "":
        # Accept Flask's default 404 page for empty order_id
        assert "Not Found" in response.text
    else:
        assert "Order not found" in response.text

# Test PATCH with invalid status (400)
@pytest.mark.parametrize("invalid_status", ["unknown", "", None, 123])
def test_patch_order_invalid_status(new_order, invalid_status):
    order_id = new_order["id"]
    patch_data = {"status": invalid_status}
    response = api_helpers.patch_api_data(f"/store/order/{order_id}", patch_data)
    assert response.status_code == 400
    assert "Invalid status" in response.text
