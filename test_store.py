from jsonschema import validate
import schemas
import api_helpers

'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''
def test_patch_order_by_id():
    all_pets_response = api_helpers.get_api_data("/pets/")
    assert all_pets_response.status_code == 200, "Expected 200 response from GET /pets/ when preparing store test data"

    all_pets = all_pets_response.json()
    next_pet_id = max(pet["id"] for pet in all_pets) + 1 if all_pets else 0
    create_pet_response = api_helpers.post_api_data(
        "/pets/",
        {
            "id": next_pet_id,
            "name": f"order-test-{next_pet_id}",
            "type": "dog",
            "status": "available",
        },
    )
    assert create_pet_response.status_code == 201, f"Expected 201 response when creating test pet_id={next_pet_id}"
    pet_id = create_pet_response.json()["id"]

    create_order_response = api_helpers.post_api_data("/store/order", {"pet_id": pet_id})

    assert create_order_response.status_code == 201, f"Expected 201 response when creating an order for pet_id={pet_id}"

    order = create_order_response.json()
    assert order["pet_id"] == pet_id, "Expected created order to reference the requested pet_id"
    assert "id" in order and order["id"], "Expected created order to include a generated order id"

    patch_response = api_helpers.patch_api_data(
        f"/store/order/{order['id']}",
        {"status": "sold"},
    )

    assert patch_response.status_code == 200, f"Expected 200 response when patching order_id={order['id']}"
    assert patch_response.json()["message"] == "Order and pet status updated successfully"

    pet_response = api_helpers.get_api_data(f"/pets/{pet_id}")
    assert pet_response.status_code == 200, f"Expected 200 response from GET /pets/{pet_id} after patch"

    pet = pet_response.json()
    validate(instance=pet, schema=schemas.pet)
    assert pet["status"] == "sold", f"Expected pet_id={pet_id} to be updated to sold after patch"
