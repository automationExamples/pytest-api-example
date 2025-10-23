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
def fresh_available_pet_id():
    import time
    new_id = int(10_000 + (time.time() % 100_000))
    new_pet = {
        "id": new_id,
        "name": f"tester-{new_id}",
        "type": "dog",
        "status": "available",
    }
    resp = api_helpers.post_api_data("/pets/", new_pet)
    
    assert resp.status_code in (201, 409)
    return new_id

def test_patch_order_by_id(fresh_available_pet_id):
    
    post_resp = api_helpers.post_api_data("/store/order", {"pet_id": fresh_available_pet_id})
    assert post_resp.status_code == 201
    order = post_resp.json()
    assert "id" in order
    order_id = order["id"]

    
    patch_resp = api_helpers.patch_api_data(f"/store/order/{order_id}", {"status": "sold"})
    assert patch_resp.status_code == 200
    assert patch_resp.json().get("message") == "Order and pet status updated successfully"

    
    pet_resp = api_helpers.get_api_data(f"/pets/{fresh_available_pet_id}")
    assert pet_resp.status_code == 200
    assert pet_resp.json()["status"] == "sold"

def test_patch_order_invalid_status(fresh_available_pet_id):
    
    post_resp = api_helpers.post_api_data("/store/order", {"pet_id": fresh_available_pet_id})
    assert post_resp.status_code == 201
    order_id = post_resp.json()["id"]

    
    bad = api_helpers.patch_api_data(f"/store/order/{order_id}", {"status": "bogus"})
    assert bad.status_code == 400

def test_patch_order_not_found():
    resp = api_helpers.patch_api_data("/store/order/does-not-exist", {"status": "sold"})
    assert resp.status_code == 404