from jsonschema import validate
from jsonschema.exceptions import ValidationError
from copy import deepcopy
import pytest
import schemas
from hamcrest import assert_that, contains_string, is_

VALID_PET_STATUSES = ("available", "sold", "pending")
PET_SCHEMA_WITH_STRING_NAME = deepcopy(schemas.pet)
PET_SCHEMA_WITH_STRING_NAME["properties"]["name"]["type"] = "string"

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

@pytest.mark.parametrize("pet_id", [3, 999999])
def test_get_by_id_404(client, pet_id):
    response = client.get(f"/pets/{pet_id}")

    assert response.status_code == 404
    assert_that(
        response.get_json()["message"],
        contains_string(f"Pet with ID {pet_id} not found"),
    )


@pytest.mark.parametrize("status", ["archived", "AVAILABLE", ""])
def test_find_by_status_400_invalid_status(client, status):
    response = client.get("/pets/findByStatus", query_string={"status": status})

    assert response.status_code == 400
    assert_that(response.get_json()["message"], contains_string("Invalid pet status"))
