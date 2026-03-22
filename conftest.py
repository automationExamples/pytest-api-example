# conftest.py
import pytest
import requests
from uuid import uuid4


@pytest.fixture(scope="session")
def base_url():
    """
    Base URL for the locally running Flask Petstore API.
    """
    return "http://127.0.0.1:5000"


@pytest.fixture
def api_client(base_url):
    """
    Reusable API client fixture.
    """
    class Client:
        def get(self, endpoint, params=None):
            return requests.get(f"{base_url}{endpoint}", params=params)

        def post(self, endpoint, json=None):
            return requests.post(f"{base_url}{endpoint}", json=json)

        def patch(self, endpoint, json=None):
            return requests.patch(f"{base_url}{endpoint}", json=json)

        def delete(self, endpoint):
            return requests.delete(f"{base_url}{endpoint}")

    return Client()


@pytest.fixture
def random_pet_payload():
    """
    Generates a valid pet payload for POST /pets/
    """
    return {
        "id": int(uuid4().int % 999999),
        "name": f"pet_{uuid4().hex[:6]}",
        "type": "dog",
        "status": "available"
    }