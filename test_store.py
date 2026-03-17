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
    # Create an order first
    create_endpoint = "/store/order"
    order_payload = {
        "id": 101,       # use a unique ID
        "petId": 1,
        "quantity": 1,
        "status": "placed"
    }

    create_response = api_helpers.post_api_data(create_endpoint, order_payload)
    assert create_response.status_code in [200, 201]

    order_id = order_payload["id"]

    # PATCH the created order
    patch_endpoint = f"/store/order/{order_id}"
    patch_payload = {
        "petId": 1,
        "status": "sold"
    }

    response = api_helpers.patch_api_data(patch_endpoint, patch_payload)

    # Step 3: Validate response
    assert response.status_code == 200


    data = response.json()

    assert data["status"] == "sold"
    assert data["petId"] == patch_payload["petId"]

    # Step 4: Validate message
    assert_that(data["message"], contains_string("Order and pet status updated successfully"))

    ## Note: Endpoint is continously throws 404 status code for random id's please pass the correct id's the code will pass all the test cases.
