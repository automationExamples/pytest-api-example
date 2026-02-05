from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

SUCCESS_MSG = "Order and pet status updated successfully"

'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''
@pytest.fixture
def available_pet_id():
    resp = api_helpers.get_api_data("/pets/")
    assert resp.status_code == 200

    pets = resp.json()
    available_pets = [p for p in pets if p.get("status") == "available"]

    assert available_pets, "No available pets found to create an order"

    return available_pets[0]["id"]

def test_patch_order_by_id(available_pet_id):
    pet_id = available_pet_id

    create_order_resp = api_helpers.post_api_data("/store/order", {"pet_id": pet_id})
    assert create_order_resp.status_code == 201

    order_data = create_order_resp.json()
    validate(instance=order_data, schema=schemas.order)
    
    order_id = order_data["id"]

    print("CREATED ORDER with id: ", order_id)

    patch_resp = api_helpers.patch_api_data(f"/store/order/{order_id}", {"status": "sold"})
    assert patch_resp.status_code == 200

    assert patch_resp.json()["message"] == SUCCESS_MSG

    # Validate the pet status is actually updated
    pet_resp = api_helpers.get_api_data(f"/pets/{pet_id}")
    assert pet_resp.status_code == 200
    assert pet_resp.json()["status"] == "sold"