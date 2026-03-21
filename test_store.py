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
import uuid

@pytest.fixture
def new_order():
    # Create a unique pet to ensure it's 'available'
    pet_id = int(str(uuid.uuid4().int)[:8])
    pet_data = {
        "id": pet_id,
        "name": "fixture_pet",
        "type": "cat",
        "status": "available"
    }
    api_helpers.post_api_data("/pets", pet_data)

    # Place an order for this new pet
    order_data = {"pet_id": pet_id}
    response = api_helpers.post_api_data("/store/order", order_data)
    
    return response.json()

def test_patch_order_by_id(new_order):
    order_id = new_order.get("id")
    
    # Validate the order uses the Order schema created in schemas.py
    validate(instance=new_order, schema=schemas.order)
    
    # Update the order status using PATCH
    patch_payload = {"status": "sold"}
    response = api_helpers.patch_api_data(f"/store/order/{order_id}", patch_payload)
    
    # 3) Validate the response codes and values
    assert response.status_code == 200
    
    # 4) Validate the response message
    resp_json = response.json()
    assert resp_json.get("message") == "Order and pet status updated successfully"
