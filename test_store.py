from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_
import random

'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''

def test_patch_order_by_id():
    create_payload = {
        "pet_id": 0
    }

    create_response = api_helpers.post_api_data("/store/order", create_payload)
    
    order_id = create_response.json()["id"]

    assert create_response.status_code == 201
    
    test_endpoint = f"/store/order/{order_id}"
    
    payload = {
        "status": "sold"
    }

    response = api_helpers.patch_api_data(test_endpoint, payload)

    assert response.status_code == 200

    response_data = response.json()
    assert response_data.get("message") == "Order and pet status updated successfully"
    
    
