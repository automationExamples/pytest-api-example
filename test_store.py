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
@pytest.fixture
def created_order():
    # 1) Get all pets and compute a unique ID
    all_pets_response = api_helpers.get_api_data("/pets/")
    assert all_pets_response.status_code == 200
    all_pets = all_pets_response.json()

    next_id = max([p["id"] for p in all_pets], default=-1) + 1

    # 2) Create a fresh AVAILABLE pet for this test run
    new_pet = {
        "id": next_id,
        "name": f"qa_pet_{next_id}",
        "type": "dog",
        "status": "available"
    }

    create_pet_response = api_helpers.post_api_data("/pets/", new_pet)
    assert create_pet_response.status_code == 201

    # 3) Create order for that fresh pet
    create_order_response = api_helpers.post_api_data("/store/order", {"pet_id": next_id})
    assert create_order_response.status_code == 201

    order = create_order_response.json()
    assert "id" in order
    assert order["pet_id"] == next_id

    return {"order_id": order["id"], "pet_id": next_id}
@pytest.mark.parametrize("new_status", ["pending", "sold", "available"])
def test_patch_order_by_id(created_order, new_status):
    order_id = created_order["order_id"]
    pet_id = created_order["pet_id"]

    # PATCH /store/order/{order_id}
    patch_response = api_helpers.patch_api_data(
        f"/store/order/{order_id}",
        {"status": new_status}
    )

    # Validate response code + message
    assert patch_response.status_code == 200
    patch_body = patch_response.json()
    assert_that(
        patch_body["message"],
        is_("Order and pet status updated successfully")
    )

    # Validate values by checking the linked pet status is updated
    pet_response = api_helpers.get_api_data(f"/pets/{pet_id}")
    assert pet_response.status_code == 200

    pet_body = pet_response.json()
    assert_that(pet_body["status"], is_(new_status))
    validate(instance=pet_body, schema=schemas.pet)
def test_patch_order_by_id_404():
    patch_response = api_helpers.patch_api_data(
        "/store/order/not-a-real-order-id",
        {"status": "sold"}
    )

    patch_body = patch_response.json()

    assert patch_response.status_code == 404
    assert_that(patch_body["message"], contains_string("Order not found"))
    validate(instance=patch_body, schema=schemas.order_patch_success)