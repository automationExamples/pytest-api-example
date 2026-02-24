from jsonschema import validate
import uuid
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
    # Create a unique available pet so this test is independent and repeatable.
    pet_id = uuid.uuid4().int % 10000000
    create_pet_response = api_helpers.post_api_data(
        "/pets/",
        {
            "id": pet_id,
            "name": "patch-test-pet",
            "type": "dog",
            "status": "available"
        }
    )
    assert create_pet_response.status_code == 201
    assert create_pet_response.json()["id"] == pet_id

    create_order_response = api_helpers.post_api_data(
        "/store/order",
        {
            "pet_id": pet_id
        }
    )
    assert create_order_response.status_code == 201
    assert create_order_response.json()["pet_id"] == pet_id
    order_id = create_order_response.json()["id"]

    patch_order_response = api_helpers.patch_api_data(
        f"/store/order/{order_id}",
        {
            "status": "sold"
        }
    )
    assert patch_order_response.status_code == 200
    assert patch_order_response.json()["message"] == "Order and pet status updated successfully"

    # Validate that the linked pet status was updated by the patch request.
    pet_response = api_helpers.get_api_data(f"/pets/{pet_id}")
    assert pet_response.status_code == 200
    assert pet_response.json()["status"] == "sold"
