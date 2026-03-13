from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

'''
TODO: Finish this test by...
1) Troubleshooting and fixing the test failure
The purpose of this test is to validate the response matches the expected schema defined in schemas.py
'''
def test_pet_schema():
    from jsonschema import validate
    import pytest
    import schemas
    import api_helpers
    from hamcrest import assert_that, contains_string, is_


    def test_pet_schema():
        test_endpoint = "/pets/1"

        response = api_helpers.get_api_data(test_endpoint)

        assert response.status_code == 200

        # Validate the response schema against the defined schema in schemas.py
        validate(instance=response.json(), schema=schemas.pet)

        # Additional sanity assertions
        data = response.json()
        assert "id" in data
        assert "name" in data
        assert isinstance(data["name"], str)


    @pytest.mark.parametrize("status", ["available", "pending", "sold"])
    def test_find_by_status_200(status):
        test_endpoint = "/pets/findByStatus"
        params = {"status": status}

        response = api_helpers.get_api_data(test_endpoint, params)
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        for item in data:
            validate(instance=item, schema=schemas.pet)
            assert item.get("status") == status


    def test_get_by_id_404():
        # Use a likely-nonexistent id
        nonexistent_id = 9999
        response = api_helpers.get_api_data(f"/pets/{nonexistent_id}")
        assert response.status_code == 404
        # ensure message contains the pet id
        assert_that(response.text, contains_string(f"Pet with ID {nonexistent_id}"))