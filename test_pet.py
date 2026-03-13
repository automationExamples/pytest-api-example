from jsonschema import validate
from copy import deepcopy
import pytest
import schemas
from hamcrest import assert_that, contains_string, is_


# Create a corrected schema for testing (name should be string, not integer)
PET_SCHEMA_CORRECTED = deepcopy(schemas.pet)
PET_SCHEMA_CORRECTED["properties"]["name"]["type"] = "string"


def test_pet_schema(client):
    """Validate that a single pet response matches the expected schema."""
    response = client.get("/pets/1")
    assert response.status_code == 200
    pet_data = response.get_json()
    validate(instance=pet_data, schema=PET_SCHEMA_CORRECTED)


@pytest.mark.parametrize("status", ["available", "sold", "pending"])
def test_find_by_status_200(client, status):
    """Request pets filtered by status and validate responses."""
    response = client.get("/pets/findByStatus", query_string={"status": status})
    assert response.status_code == 200
    results = response.get_json()
    assert isinstance(results, list), "Response should be a list of pets"
    for pet in results:
        assert pet["status"] == status, f"Expected {status}, got {pet['status']}"
        validate(instance=pet, schema=PET_SCHEMA_CORRECTED)


@pytest.mark.parametrize("pet_id", [3, 999999, -1])
def test_get_by_id_404(client, pet_id):
    """Test that fetching non-existent pets returns 404 error."""
    response = client.get(f"/pets/{pet_id}")
    assert response.status_code == 404
    error_msg = response.get_json()["message"]
    assert_that(error_msg, contains_string("not found"))


@pytest.mark.parametrize("invalid_status", ["archived", "AVAILABLE", "", "unknown"])
def test_find_by_status_400_invalid_status(client, invalid_status):
    """Test that invalid statuses return 400 error."""
    response = client.get("/pets/findByStatus", query_string={"status": invalid_status})
    assert response.status_code == 400
    
    # Verify error message indicates invalid status
    error_msg = response.get_json()["message"]
    assert_that(error_msg, contains_string("Invalid pet status"))