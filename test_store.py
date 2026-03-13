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
def sample_order():
    """Create an order for testing PATCH operations"""
    order_payload = {"pet_id": 0}
    resp = api_helpers.post_api_data("/store/order", order_payload)
    return resp.json()

def test_patch_order_by_id(sample_order):
    order_id = sample_order["id"]
    
    # Update order status to sold
    update_payload = {"status": "sold"}
    response = api_helpers.patch_api_data(f"/store/order/{order_id}", update_payload)
    assert response.status_code == 200
    assert response.json()["message"] == "Order and pet status updated successfully"
    
    # Try updating to pending status as well
    update_payload["status"] = "pending"
    response = api_helpers.patch_api_data(f"/store/order/{order_id}", update_payload)
    assert response.status_code == 200
    assert response.json()["message"] == "Order and pet status updated successfully"

@pytest.mark.parametrize("invalid_order_id", ["invalid-id", "00000000-0000-0000-0000-000000000000"])
def test_patch_order_by_id_404(invalid_order_id):
    """Verify PATCH fails gracefully for non-existent orders"""
    update_payload = {"status": "sold"}
    response = api_helpers.patch_api_data(f"/store/order/{invalid_order_id}", update_payload)
    
    assert response.status_code == 404
    error_msg = response.json()["message"]
    assert_that(error_msg, contains_string("not found"))
