import api_helpers


def test_patch_order_by_id():
    create_order_payload = {
        "pet_id": 0
    }

    create_response = api_helpers.post_api_data("/store/order", create_order_payload)
    assert create_response.status_code == 201

    order = create_response.json()
    order_id = order["id"]

    patch_payload = {
        "status": "sold"
    }

    patch_response = api_helpers.patch_api_data(f"/store/order/{order_id}", patch_payload)
    assert patch_response.status_code == 200
    assert patch_response.json()["message"] == "Order and pet status updated successfully"

    pet_response = api_helpers.get_api_data("/pets/0")
    assert pet_response.status_code == 200
    assert pet_response.json()["status"] == "sold"