from urllib import response
from jsonschema import validate
import pytest
import schemas
import api_helpers
import uuid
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
def order_patch_data():
    # Step 1: Create order
    create_response = api_helpers.post_api_data(
        "/store/order",
        {"pet_id": 0}
    )

    assert create_response.status_code == 201

    order_id = create_response.json()["id"]

    # Step 2: Return PATCH data
    return {
        "order_id": order_id,
        "payload": {
            "pet_id": 0
        }
    }



def test_patch_order_by_id(order_patch_data):
    response = api_helpers.patch_api_data(
        f"/store/order/{order_patch_data['order_id']}",
        order_patch_data["payload"]
    )

    # Validate response code
    assert_that(response.status_code, is_(200))

    response_json = response.json()

    # Validate response fields
    assert "id" in response_json
    assert "pet_id" in response_json
    assert_that(response_json["pet_id"], is_(0))
