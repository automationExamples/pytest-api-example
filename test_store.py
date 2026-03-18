import api_helpers
import time

'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''
def test_patch_order_by_id():
    available_response = api_helpers.get_api_data(
        "/pets/findByStatus",
        {"status": "available"}
    )
    assert available_response.status_code == 200

    available_pets = available_response.json()
    if len(available_pets) == 0:
        pet_id = int(time.time() * 1000) % 1000000000
        create_pet_response = api_helpers.post_api_data(
            "/pets/",
            {
                "id": pet_id,
                "name": f"pet-{pet_id}",
                "type": "dog",
                "status": "available"
            }
        )
        assert create_pet_response.status_code == 201
    else:
        pet_id = available_pets[0]["id"]

    create_order_response = api_helpers.post_api_data(
        "/store/order",
        {"pet_id": pet_id}
    )
    assert create_order_response.status_code == 201

    order = create_order_response.json()
    order_id = order["id"]

    patch_response = api_helpers.patch_api_data(
        f"/store/order/{order_id}",
        {"status": "sold"}
    )
    assert patch_response.status_code == 200
    assert patch_response.json()["message"] == "Order and pet status updated successfully"

    pet_response = api_helpers.get_api_data(f"/pets/{pet_id}")
    assert pet_response.status_code == 200
    assert pet_response.json()["status"] == "sold"
