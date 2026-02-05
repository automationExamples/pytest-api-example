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
    # create a new order for an pet which is available
    create_order_endpoint = "/store/order"
    new_order = {"pet_id": 0}

    create_response = api_helpers.post_api_data(create_order_endpoint, new_order)

    # Validate 201 response code 
    assert create_response.status_code == 201

    created_order = create_response.json()

    # validate created order schema
    validate(instance=created_order, schema=schemas.order)

    order_id = created_order["id"]
    pet_id = created_order["pet_id"]

    # patch order status
    patch_endpoint = f"/store/order/{order_id}"
    patch_body = {"status": "sold"}

    patch_response = api_helpers.patch_api_data(patch_endpoint, patch_body)

    # Validate 200 response code 
    assert patch_response.status_code == 200

    patch_body_response = patch_response.json()

    # Validate response message
    assert_that(
        patch_body_response["message"],
        is_("Order and pet status updated successfully")
    )

    # Verify pet status updated
    pet_response = api_helpers.get_api_data(f"/pets/{pet_id}")
    assert pet_response.status_code == 200

    pet = pet_response.json()
    assert pet["status"] == "sold"
    validate(instance=pet, schema=schemas.pet)
