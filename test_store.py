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
def test_patch_order_by_id(order_payload):
    # Find an available pet
    pet_response = api_helpers.get_api_data("/pets/findByStatus", {"status": "available"})
    assert pet_response.status_code == 200

    pet_data = pet_response.json()
    assert isinstance(pet_data, list)
    assert len(pet_data) > 0

    pet_id = pet_data[0]["id"]

    # Create an order for that pet
    create_endpoint = "/store/order"
    create_payload = {
        "pet_id": pet_id
    }

    create_endpoint = "/store/order"
    create_response = api_helpers.post_api_data(create_endpoint, create_payload)
    assert create_response.status_code == 201

    create_data = create_response.json()
    order_id = create_data["id"]

    # Patch the created order    
    #order_id = 1
    test_endpoint = f"/store/order/{order_id}"

    response = api_helpers.patch_api_data(test_endpoint, order_payload)

    print("PATCH endpoint:", test_endpoint)
    print("PATCH status:", response.status_code)
    print("PATCH body:", response.text)

    assert response.status_code == 200

    response_data = response.json()

    validate(instance=response_data, schema=schemas.order)
    assert "message" in response_data
    assert response_data["message"] == "Order and pet status updated successfully"

    if "orderId" in response_data:
        assert response_data["orderId"] == order_id

    if "petId" in response_data:
        assert response_data["petId"] == order_payload["petId"]

    if "status" in response_data:
        assert response_data["status"] == order_payload["status"]