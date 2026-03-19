from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_
from test_data import (
    Endpoints, PET_STATUSES, INVALID_PET_STATUSES, PetFactory,
    EXPECTED_PET_NOT_FOUND_MSG, EXPECTED_INVALID_STATUS_MSG
)


def test_pet_schema(create_pet):
    """Validate that the GET /pets/{id} response matches the pet schema."""
    response = api_helpers.get_api_data(Endpoints.pet(create_pet["id"]))

    assert_that(response.status_code, is_(200))

    validate(instance=response.json(), schema=schemas.pet)


@pytest.mark.parametrize("status", PET_STATUSES)
def test_find_by_status_200(status):
    """Validate filtering pets by status returns correct results."""
    pet_data = PetFactory.create(status=status)
    api_helpers.post_api_data(Endpoints.PETS, pet_data)

    response = api_helpers.get_api_data(Endpoints.PETS_FIND_BY_STATUS, {"status": status})

    assert_that(response.status_code, is_(200))

    pets = response.json()
    assert len(pets) > 0, f"Expected at least one pet with status '{status}'"

    for pet in pets:
        assert_that(pet["status"], is_(status))
        validate(instance=pet, schema=schemas.pet)


@pytest.mark.parametrize("pet_id", PetFactory.nonexistent_ids())
def test_get_by_id_404(pet_id):
    """Validate that requesting a non-existent pet returns 404."""
    response = api_helpers.get_api_data(Endpoints.pet(pet_id))

    assert_that(response.status_code, is_(404))
    assert_that(response.json()["message"], contains_string(EXPECTED_PET_NOT_FOUND_MSG))


@pytest.mark.parametrize("bad_status", INVALID_PET_STATUSES)
def test_find_by_status_400(bad_status):
    """Validate that an invalid status returns 400."""
    response = api_helpers.get_api_data(Endpoints.PETS_FIND_BY_STATUS, {"status": bad_status})

    assert_that(response.status_code, is_(400))
    assert_that(response.json()["message"], contains_string(EXPECTED_INVALID_STATUS_MSG))
