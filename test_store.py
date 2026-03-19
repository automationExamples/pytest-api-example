import logging
from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_
from test_data import (
    Endpoints, PetFactory, ORDER_PATCH_STATUSES,
    EXPECTED_ORDER_UPDATE_MSG, EXPECTED_ORDER_NOT_FOUND_MSG
)

logger = logging.getLogger(__name__)


@pytest.fixture
def create_order():
    """Create a unique pet and place an order for it, yielding the order and pet IDs."""
    pet_data = PetFactory.create()
    pet_id = pet_data["id"]

    logger.info("Creating pet with id=%d", pet_id)
    pet_response = api_helpers.post_api_data(Endpoints.PETS, pet_data)
    assert pet_response.status_code == 201

    logger.info("Placing order for pet id=%d", pet_id)
    order_response = api_helpers.post_api_data(Endpoints.STORE_ORDER, {"pet_id": pet_id})
    assert order_response.status_code == 201

    order_data = order_response.json()
    validate(instance=order_data, schema=schemas.order)

    yield order_data["id"], pet_id


@pytest.mark.parametrize("new_status", ORDER_PATCH_STATUSES)
def test_patch_order_by_id(create_order, new_status):
    """Validate that PATCH /store/order/{order_id} updates the order and pet status."""
    order_id, pet_id = create_order

    response = api_helpers.patch_api_data(
        Endpoints.order(order_id),
        {"status": new_status}
    )

    assert_that(response.status_code, is_(200))

    body = response.json()
    validate(instance=body, schema=schemas.order_update_response)
    assert_that(body["message"], is_(EXPECTED_ORDER_UPDATE_MSG))

    pet_response = api_helpers.get_api_data(Endpoints.pet(pet_id))
    assert_that(pet_response.status_code, is_(200))
    assert_that(pet_response.json()["status"], is_(new_status))


def test_patch_order_not_found():
    """Validate that patching a non-existent order returns 404."""
    fake_order_id = "non-existent-order-id"

    response = api_helpers.patch_api_data(
        Endpoints.order(fake_order_id),
        {"status": ORDER_PATCH_STATUSES[0]}
    )

    assert_that(response.status_code, is_(404))
    assert_that(response.json()["message"], contains_string(EXPECTED_ORDER_NOT_FOUND_MSG))
