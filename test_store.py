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

#the end point expects a valid status update 
def test_patch_order_by_id():
    #create new pet
    new_pet = {
        "id": 999,
        "name": "Luna",
        "type": "dog",
        "status": "available"
    }
    pet_response = api_helpers.post_api_data("/pets", new_pet)
    assert pet_response.status_code == 201

    #place an order for the pet
    order_data = {
        "pet_id": 999
    }
    order_response = api_helpers.post_api_data("/store/order", order_data)
    assert order_response.status_code == 201
    order_id = order_response.json()["id"]

    #update or patch the order to mark it as sold
    patch_data = {
        "status": "sold"
    }
    patch_response = api_helpers.patch_api_data(f"/store/order/{order_id}", patch_data)
    assert patch_response.status_code == 200
    assert patch_response.json()["message"] == "Order and pet status updated successfully"

    #verify the pets status
    updated_pet_response = api_helpers.get_api_data("/pets/999")
    assert updated_pet_response.status_code == 200
    assert updated_pet_response.json()["status"] == "sold"