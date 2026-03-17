from jsonschema import validate
from jsonschema.exceptions import ValidationError
from copy import deepcopy
import pytest
import schemas
from hamcrest import assert_that, contains_string, is_

VALID_PET_STATUSES = ("available", "sold", "pending")
PET_SCHEMA_WITH_STRING_NAME = deepcopy(schemas.pet)
PET_SCHEMA_WITH_STRING_NAME["properties"]["name"]["type"] = "string"

# Verifies a single pet response against the shared contract and exposes the known schema defect.
@pytest.mark.xfail(
    strict=True,
    raises=ValidationError,
    reason="Known defect: schemas.pet defines 'name' as integer while the API returns a string.",
)
def test_pet_schema(client):
    response = client.get("/pets/1")

    assert response.status_code == 200
    assert_that(response.get_json()["name"], is_("ranger"))

    # Keep the shared schema defect visible without editing the contract file.
    validate(instance=response.get_json(), schema=schemas.pet)

# Verifies each valid status returns 200 and every pet matches the requested status and schema.
@pytest.mark.parametrize("status", VALID_PET_STATUSES)
def test_find_by_status_200(client, status):
    response = client.get("/pets/findByStatus", query_string={"status": status})

    assert response.status_code == 200

    pets = response.get_json()
    assert isinstance(pets, list)

    # Use a test-local schema copy so the known contract defect does not prevent
    # validation of every object returned by the endpoint.
    for pet in pets:
        assert_that(pet["status"], is_(status))
        validate(instance=pet, schema=PET_SCHEMA_WITH_STRING_NAME)

# Verifies missing pet IDs return a 404 response with the expected error message.
@pytest.mark.parametrize("pet_id", [3, 999999])
def test_get_by_id_404(client, pet_id):
    response = client.get(f"/pets/{pet_id}")

    assert response.status_code == 404
    assert_that(
        response.get_json()["message"],
        contains_string(f"Pet with ID {pet_id} not found"),
    )


# Verifies unsupported status strings are rejected with a 400 response.
@pytest.mark.parametrize("status", ["archived", "AVAILABLE", ""])
def test_find_by_status_400_invalid_status(client, status):
    response = client.get("/pets/findByStatus", query_string={"status": status})

    assert response.status_code == 400
    assert_that(response.get_json()["message"], contains_string("Invalid pet status"))


# Verifies type-like query values that are not valid statuses are rejected with a 400 response.
@pytest.mark.parametrize("status", ["true", "None", "[]", "{}"])
def test_find_by_status_400_invalid_status_type_like_values(client, status):
    response = client.get("/pets/findByStatus", query_string={"status": status})

    assert response.status_code == 400
    assert_that(response.get_json()["message"], contains_string("Invalid pet status"))
