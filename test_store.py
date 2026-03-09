# clear not used import
import api_helpers

'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''
# Completed:
# - Queried the API for a pet with status "available" to ensure the test uses valid data.
# - Created an order using POST /store/order in order to obtain a valid order_id.
# - Sent a PATCH request to /store/order/{order_id} to update the order status.
# - Validated the HTTP response code.
# - Verified the API returned the expected success message:
#   "Order and pet status updated successfully".
def test_patch_order_by_id():

    # Step 1: Retrieve an available pet dynamically
    available_pet_response = api_helpers.get_api_data("/pets/findByStatus",params={"status": "available"})

    assert available_pet_response.status_code == 200

    available_pets = available_pet_response.json()

    assert len(available_pets) > 0
    pet_id = available_pets[0]["id"]

    # Step 2: Create an order for the selected pet
    create_order_endpoint = "/store/order"
    create_order_payload = {
        "pet_id": pet_id
    }

    create_order_response = api_helpers.post_api_data(
        create_order_endpoint,
        create_order_payload
    )

    assert create_order_response.status_code == 201

    create_order_json = create_order_response.json()
    order_id = create_order_json["id"]

    # Step 3: Update the order using PATCH
    patch_endpoint = f"/store/order/{order_id}"
    patch_payload = {"status": "sold"}

    response = api_helpers.patch_api_data(patch_endpoint, patch_payload)

    # Step 4: Validate response
    assert response.status_code == 200

    response_json = response.json()

    assert response_json["message"] == "Order and pet status updated successfully"