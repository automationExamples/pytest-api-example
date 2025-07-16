from jsonschema import validate
import pytest
import schemas
import api_helpers
import random

'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''
#create a new pet that is available
def test_patch_order_by_id():
    pet_id = random.randint(1000, 9999)
    create_pet = {
        "id": pet_id,
        "name": "Boomer",
        "type": "dog",
        "status": "available"
        }
    pet_response = api_helpers.post_api_data("/pets/", create_pet)
    assert pet_response.status_code in [200,201]

    #place an order for the pet
    order_data = {"pet_id": pet_id}
    order_response = api_helpers.post_api_data("/store/order", order_data)
    assert order_response.status_code == 201
    
    order_id = order_response.json()["id"]
    patch_data = {"status": "sold"}
    patch_response = api_helpers.patch_api_data(f"/store/order/{order_id}",patch_data)
    assert patch_response.status_code == 200
    assert patch_response.json().get("message") == "Order and pet status updated successfully"

    # verify the pet status is 'sold' 
    updated_pet = api_helpers.get_api_data(f"/pets/{pet_id}")
    assert updated_pet.status_code == 200
    assert updated_pet.json()["status"] == "sold"
