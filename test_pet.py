from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_


def _unwrap_pet(body: object) -> object:
    """
    Supports APIs that return:
      - pet directly: { ... }
      - wrapped: {"pet": {...}} or {"data": {...}}
    """
    if isinstance(body, dict) and "pet" in body and isinstance(body["pet"], (dict, list)):
        return body["pet"]
    if isinstance(body, dict) and "data" in body and isinstance(body["data"], (dict, list)):
        return body["data"]
    return body


def test_pet_schema():
    test_endpoint = "/pets/1"

    response = api_helpers.get_api_data(test_endpoint)
    assert response.status_code == 200

    body = _unwrap_pet(response.json())

    # Validate the response schema against schemas.pet
    validate(instance=body, schema=schemas.pet)


@pytest.mark.parametrize("status", ["available", "pending", "sold"])
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {"status": status}

    response = api_helpers.get_api_data(test_endpoint, params)
    assert response.status_code == 200

    body = _unwrap_pet(response.json())

    # findByStatus should return a list of pets
    assert isinstance(body, list), f"Expected list, got {type(body)}: {body}"

    for pet in body:
        # Validate schema for each pet
        validate(instance=pet, schema=schemas.pet)

        # Validate status matches requested status
        assert_that(pet.get("status"), is_(status))


@pytest.mark.parametrize("pet_id", [-1, 999999999])
def test_get_by_id_404(pet_id):
    test_endpoint = f"/pets/{pet_id}"

    response = api_helpers.get_api_data(test_endpoint)
    assert response.status_code == 404

    # Validate error message (supports common keys)
    try:
        body = response.json()
    except Exception:
        body = response.text

    if isinstance(body, dict):
        msg = body.get("message") or body.get("error") or body.get("detail") or str(body)
    else:
        msg = str(body)

    assert_that(msg.lower(), contains_string("not"))
