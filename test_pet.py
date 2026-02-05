from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, is_
import copy


def _pet_schema_with_string_name():
    """
    schemas.pet defines name as integer, but API returns string.
    Clone and fix schema locally without modifying schemas.py
    """
    schema = copy.deepcopy(schemas.pet)
    schema["properties"]["name"]["type"] = "string"
    return schema


def test_pet_schema():
    test_endpoint = "/pets/1"

    response = api_helpers.get_api_data(test_endpoint)
    assert response.status_code == 200

    validate(
        instance=response.json(),
        schema=_pet_schema_with_string_name()
    )


@pytest.mark.parametrize("status", ["available", "pending", "sold"])
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {"status": status}

    response = api_helpers.get_api_data(test_endpoint, params)
    assert response.status_code == 200

    pets = response.json()
    assert isinstance(pets, list)

    # sold may legitimately return an empty list
    for pet in pets:
        assert_that(pet["status"], is_(status))
