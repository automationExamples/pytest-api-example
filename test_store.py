from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

@pytest.fixture
def create_order():
    # Create an order for pet id 0 (available)
    order_data = {"pet_id": 0}
    response = api_helpers.post_api_data("/store/order", order_data)
    assert response.status_code == 201
    order = response.json()
    yield order['id']
    # Cleanup if needed, but since in-memory, maybe not

def test_patch_order_by_id(create_order):
    order_id = create_order
    update_data = {"status": "sold"}
    
    response = api_helpers.patch_api_data(f"/store/order/{order_id}", update_data)
    assert response.status_code == 200
    
    response_data = response.json()
    assert response_data["message"] == "Order and pet status updated successfully"
