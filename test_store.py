from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_
import uuid
import time

'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''
def test_patch_order_by_id():

    # create the pet (POST), this ensures we dont run out of avilable pets
    rand_id = int(uuid.uuid4().int & 0x7fffffff)
    # readable unique name
    rand_name = f"order-{uuid.uuid4().hex[:8]}"
    print(f"Generated order id: {rand_id}, name: {rand_name}")
    order_payload = {
            "id": rand_id,
            "name": rand_name,
            "type": "cat",
            "status": "available"
                    }
    create_resp = api_helpers.post_api_data("/pets/", order_payload)
    assert create_resp.status_code==201, f"Unexpected create status: {create_resp.status_code} / {create_resp.text}"
    
    
    # find an available pet to place an order against
    resp = api_helpers.get_api_data("/pets/findByStatus", {"status": "available"})
    assert resp.status_code == 200, f"findByStatus failed: {resp.status_code} / {resp.text}"
    available_pets = resp.json()
    assert available_pets, "No available pets to create an order"
    pet = available_pets[0]
    pet_id = pet.get("id")

    # create the order (POST)
    order_payload = {"pet_id": pet_id}
    create_resp = api_helpers.post_api_data("/store/order", order_payload)
    assert create_resp.status_code==201, f"Unexpected create status: {create_resp.status_code} / {create_resp.text}"
    created = create_resp.json()
    order_id = created.get("id")
    assert order_id, f"Order creation did not return id: {create_resp.text}"

    test_endpoint = f"/store/order/{order_id}"

    # update the order -> change status to 'sold'
    patch_payload = {"status": "sold"}
    patch_resp = api_helpers.patch_api_data(test_endpoint, patch_payload)
    assert patch_resp.status_code == 200, f"Unexpected patch status: {patch_resp.status_code} / {patch_resp.text}"

    patch_json = patch_resp.json() 
    message = patch_json.get("message", "")
    assert_that(message, contains_string("Order and pet status updated successfully"))

    # verify the pet status was updated
    pet_resp = api_helpers.get_api_data(f"/pets/{pet_id}")
    assert pet_resp.status_code == 200, f"Failed to fetch pet: {pet_resp.status_code} / {pet_resp.text}"
    pet_after = pet_resp.json()
    assert_that(pet_after.get("status"), is_("sold"))