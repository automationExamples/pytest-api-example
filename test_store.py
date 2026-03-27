from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_
import uuid

'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''
def test_patch_order_by_id():
    #Create a unique pet that is guaranteed to be available for Ordering
    pet_id = (uuid.uuid4().int % 1000000) + 1000
    pet_data = {
        "id": pet_id,
        "name": f"TestPet{pet_id}",
        "type": "cat",
        "status": "available"
    }

    create_pet_response = api_helpers.post_api_data("/pets", pet_data)
    assert create_pet_response.status_code == 201

    #place an order for the newly created pet
    create_order_response = api_helpers.post_api_data("/store/order", {
        "pet_id": pet_id
    })
    assert create_order_response.status_code == 201
    
    order_id = create_order_response.json()["id"]

    #Now update the order status to 'sold' using PATCH
    patch_response = api_helpers.patch_api_data(f"/store/order/{order_id}", {
        "status": "sold"
    })
    assert patch_response.status_code == 200
    assert_that(patch_response.text, contains_string("Order and pet status updated successfully"))

    #verify the related pet status is also updated to 'sold'
    get_pet_response = api_helpers.get_api_data(f"/pets/{pet_id}")
    assert get_pet_response.status_code == 200
    assert_that(get_pet_response.json()["status"], is_("sold"))
