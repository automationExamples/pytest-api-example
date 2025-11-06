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
def test_patch_order_by_id():
  

    
    new_order = {"pet_id": 0}
    post_response = api_helpers.post_api_data("/store/order", new_order)

    
    assert post_response.status_code == 201, f"Expected 201 but got {post_response.status_code}"
    order_data = post_response.json()
    order_id = order_data["id"]

    
    update_payload = {"status": "sold"}
    patch_endpoint = f"/store/order/{order_id}"
    patch_response = api_helpers.patch_api_data(patch_endpoint, update_payload)

    
    assert patch_response.status_code == 200, f"Expected 200 but got {patch_response.status_code}"
    response_json = patch_response.json()
    
    assert "message" in response_json
    assert_that(response_json["message"], contains_string("Order and pet status updated successfully"))

  
    pet_response = api_helpers.get_api_data("/pets/0")
    assert pet_response.status_code == 200
    assert pet_response.json()["status"] == "sold"
