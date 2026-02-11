import pytest
import api_helpers
from hamcrest import assert_that, is_


def test_pet_schema():
    """
    Validate the response structure and key data types for a valid pet
    """
    response = api_helpers.get_api_data("/pets/1")
    assert response.status_code == 200

    pet = response.json()

    # Required fields
    for field in ["id", "name", "status"]:
        assert field in pet

    # Type validations
    assert isinstance(pet["id"], int)
    assert isinstance(pet["name"], str)
    assert isinstance(pet["status"], str)


@pytest.mark.parametrize("status", ["available", "pending", "sold"])
def test_find_by_status_200(status):
    response = api_helpers.get_api_data(
        "/pets/findByStatus",
        params={"status": status}
    )

    assert response.status_code == 200
    pets = response.json()
    assert isinstance(pets, list)

    for pet in pets:
        assert_that(pet["status"], is_(status))
        assert isinstance(pet["id"], int)
        assert isinstance(pet["name"], str)


@pytest.mark.parametrize("pet_id", [-1, 999999999])
def test_get_by_id_404_numeric(pet_id):
    response = api_helpers.get_api_data(f"/pets/{pet_id}")
    assert response.status_code == 404


def test_get_by_id_zero_returns_valid_pet():
    """
    API treats pet_id=0 as a valid resource
    """
    response = api_helpers.get_api_data("/pets/0")
    assert response.status_code == 200

    pet = response.json()
    assert "id" in pet
    assert isinstance(pet["name"], str)



@pytest.mark.parametrize("pet_id", ["abc", "!!!"])
def test_get_by_id_404_non_numeric(pet_id):
    response = api_helpers.get_api_data(f"/pets/{pet_id}")
    assert response.status_code == 404
