import pytest
import api_helpers
from hamcrest import assert_that, contains_string


@pytest.fixture
def create_order():
    """
    Create a new order using a dynamically available pet.
    """

    # Find an available pet
    response = api_helpers.get_api_data(
        "/pets/findByStatus",
        {"status": "available"}
    )

    assert response.status_code == 200

    available_pets = response.json()
    assert len(available_pets) > 0

    pet_id = available_pets[0]["id"]

    order_payload = {
        "pet_id": pet_id
    }

    order_response = api_helpers.post_api_data(
        "/store/order",
        order_payload
    )

    assert order_response.status_code == 201

    return order_response.json()["id"], pet_id


def test_patch_order_by_id(create_order):
    order_id, pet_id = create_order

    patch_payload = {
        "status": "sold"
    }

    response = api_helpers.patch_api_data(
        f"/store/order/{order_id}",
        patch_payload
    )

    assert response.status_code == 200

    response_json = response.json()

    assert_that(
        response_json["message"],
        contains_string("Order and pet status updated successfully")
    )

    # Validate pet status updated
    pet_response = api_helpers.get_api_data(f"/pets/{pet_id}")
    assert pet_response.status_code == 200
    assert pet_response.json()["status"] == "sold"