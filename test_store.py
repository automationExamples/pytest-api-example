from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run **I was not able to complete
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test **I was not able to complete
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''
def test_patch_order_by_id():
    create_body = {"pet_id": 0} #Store the pet_id 0 from the in-memory list in app.py, is currently "available"
    create_response = api_helpers.post_api_data("/store/order", create_body) #Calls POST /store/order to place an order
    assert create_response.status_code == 201 #Checks the order was created
    order_id = create_response.json()["id"] #Store the new order ID so we can patch it
    
    patch_body = {"status": "sold"} #Updating the order status to "sold"
    patch_response = api_helpers.patch_api_data(f"/store/order/{order_id}", patch_body) #Send PATCH request
    assert patch_response.status_code == 200 #Checks that the PATCH passed
    patch_json = patch_response.json() #Store the PATCH response body
    assert patch_json["message"] == "Order and pet status updated successfully" #Check that the message text matches the requirement
    
    pet_check_response = api_helpers.get_api_data(f"/pets/{create_body['pet_id']}") #Stores the pet after the update
    assert pet_check_response.status_code == 200 #Checks that the pet lookup passed
    assert pet_check_response.json()["status"] == "sold" #Checks that the pet status is now "sold"
    
    bad_patch_body = {"status": "pizza"} #Tests to see how it handles an invalid status like "pizza"
    bad_patch_response = api_helpers.patch_api_data(f"/store/order/{order_id}", bad_patch_body) #Test sending a bad PATCH
    assert bad_patch_response.status_code == 400 #Check that the API returns 400 for invalid status