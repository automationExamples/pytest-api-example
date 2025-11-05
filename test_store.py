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
def create_order():
    order_payload = {
        "pet_id": 0,
        "complete": False
    }
    
    response = api_helpers.post_api_data("/store/order", order_payload)
    if response.status_code != 201:
        pytest.fail(f"Failed to create order. Status: {response.status_code}, Response: {response.text}, Headers: {response.headers}")
    
    order = response.json()
    assert isinstance(order, dict), f"Expected dict response, got {type(order)}"
    assert "id" in order, f"Order response missing 'id' field: {order}"
    assert "pet_id" in order, f"Order response missing 'pet_id' field: {order}"
    
    validate(instance=order, schema=schemas.order)
    yield order

def test_patch_order_by_id(create_order):
    order = create_order
    assert "id" in order, "Order fixture did not return required 'id' field"
    order_id = order["id"]
    
    patch_payload = {
        "status": "sold",
        "pet_id": order["pet_id"]
    }
    response = api_helpers.patch_api_data(f"/store/order/{order_id}", patch_payload)
    
    assert response.status_code == 200
    assert_that(response.json().get("message"), is_("Order and pet status updated successfully"))
    
    pet_response = api_helpers.get_api_data(f"/pets/{order['pet_id']}")
    assert pet_response.status_code == 200
    assert_that(pet_response.json().get("status"), is_("sold"))
