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
def order_factory():
    # Retrieve pets with 'available' status
    pets_response = api_helpers.get_api_data("/pets/findByStatus", {"status": "available"})
    available_pets = pets_response.json()
    assert len(available_pets) > 0, "No pets available for ordering."
    chosen_pet = available_pets[0]
    # Submit a new order for the selected pet
    new_order = {"pet_id": chosen_pet["id"]}
    order_resp = api_helpers.post_api_data("/store/order", new_order)
    assert order_resp.status_code == 201
    return order_resp.json()

def test_patch_order_by_id(order_factory):
    current_order = order_factory
    oid = current_order["id"]
    update_payload = {"status": "sold"}
    patch_resp = api_helpers.patch_api_data(f"/store/order/{oid}", update_payload)
    assert patch_resp.ok
    result = patch_resp.json()
    assert result.get("message") == "Order and pet status updated successfully"
