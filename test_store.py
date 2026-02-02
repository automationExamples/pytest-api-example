# test_store.py
from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, is_


'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
3) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
4) Validate the response codes and values
5) Validate the response message "Order and pet status updated successfully"
'''


# ---------------------------
# TODO 2 (Optional improvement)
# Fixture to obtain an available pet (or create one if none exist)
# ---------------------------
@pytest.fixture
def available_pet_id():
    """
    Purpose:
    - We need an 'available' pet to successfully POST /store/order.
    - If none are available (because server state changed), create one.
    """

    # 1) Try to find an available pet
    response = api_helpers.get_api_data("/pets/findByStatus", params={"status": "available"})
    assert response.status_code == 200

    pets = response.json()
    if len(pets) > 0:
        return pets[0]["id"]

    # 2) If none available, create a new pet (unique ID) via POST /pets/
    # Using a high ID reduces chance of conflict with seeded data (0,1,2).
    new_pet = {"id": 99999, "name": "testpet", "type": "dog", "status": "available"}
    create_response = api_helpers.post_api_data("/pets/", data=new_pet)

    # If it already exists (409), that's okay—then we can still use it.
    assert create_response.status_code in (201, 409)

    return new_pet["id"]


# ---------------------------
# TODO 2 (Optional improvement)
# Fixture to create an order we can PATCH
# ---------------------------
@pytest.fixture
def created_order(available_pet_id):
    """
    Purpose:
    - Create a real order using POST /store/order so we get a valid order_id.
    """

    response = api_helpers.post_api_data("/store/order", data={"pet_id": available_pet_id})
    assert response.status_code == 201

    order = response.json()

    # TODO 4: Validate response values
    assert "id" in order
    assert "pet_id" in order
    assert_that(order["pet_id"], is_(available_pet_id))

    # TODO 3 (Optional): Validate schema if you added schemas.order
    if hasattr(schemas, "order"):
        validate(instance=order, schema=schemas.order)

    return order


# ---------------------------
# TODO 1 - PATCH test implementation
# ---------------------------
'''
TODO: Finish this test by...
1) Implement PATCH /store/order/{order_id}
2) Validate response code
3) Validate response message "Order and pet status updated successfully"
'''
@pytest.mark.parametrize("new_status", ["pending", "sold", "available"])
def test_patch_order_by_id(created_order, new_status):
    """
    Purpose:
    - Patch an existing order to update its status
    - Verify status code 200
    - Verify success message in response
    """

    order_id = created_order["id"]
    endpoint = f"/store/order/{order_id}"

    # TODO 1: PATCH request /store/order/{order_id}
    response = api_helpers.patch_api_data(endpoint, data={"status": new_status})

    # TODO 4: Validate response code
    assert response.status_code == 200

    body = response.json()

    # TODO 5: Validate response message
    assert "message" in body
    assert_that(body["message"], is_("Order and pet status updated successfully"))
