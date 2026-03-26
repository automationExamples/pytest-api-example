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

#using pytest fixture to create an order for available pet
@pytest.fixture
def create_order():
    # Create a new order for testing
    order_data = {
        "pet_id": 2 # Assuming pet with id 2 exists and is available
    }
    response = api_helpers.post_api_data('/store/order', order_data)
    assert response.status_code == 201
    order = response.json()
    yield order

    #revert/clean up
    order_id = order['id']
    test_endpoint = f'/store/order/{order_id}'
    update_data = {
        "status": 'available'
    }
    response = api_helpers.patch_api_data(test_endpoint, update_data)

@pytest.mark.parametrize("status", [("sold"),("pending")])
def test_patch_order_by_id(create_order,status):
    order = create_order

    # Validate the response schema against the defined schema in schemas.py
    validate(instance=order, schema=schemas.order)

    order_id = order['id']


    test_endpoint = f'/store/order/{order_id}'
    update_data = {
        "status": status
    }
    response = api_helpers.patch_api_data(test_endpoint, update_data)
    
    assert response.status_code == 200
    response_data = response.json()
    assert response_data["message"] == "Order and pet status updated successfully"

     