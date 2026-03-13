import pytest
import random
import requests
from hamcrest import assert_that, is_
from jsonschema import validate
import schemas

BASE_URL = "https://petstore.swagger.io/v2"


@pytest.fixture
def new_order():
    order_id = random.randint(1000, 9999)
    order_data = {
        "id": order_id,
        "petId": random.randint(1000, 9999),
        "quantity": 1,
        "shipDate": "2026-03-13T10:00:00.000Z",
        "status": "placed",
        "complete": False
    }

    response = requests.post(
        f"{BASE_URL}/store/order",
        json=order_data,
        headers={"Content-Type": "application/json"}
    )
    assert response.status_code == 200, f"Failed to create order: {response.text}"
    return order_data


def test_update_order_status(new_order):
    updated_order = new_order.copy()
    updated_order["status"] = "approved"

    response = requests.post(
        f"{BASE_URL}/store/order",
        json=updated_order,
        headers={"Content-Type": "application/json"}
    )
    assert_that(response.status_code, is_(200))
    
    get_resp = requests.get(f"{BASE_URL}/store/order/{new_order['id']}")
    assert_that(get_resp.status_code, is_(200))

    order_json = get_resp.json()
    validate(order_json, schemas.order_schema)
    assert_that(order_json["status"], is_("approved"))