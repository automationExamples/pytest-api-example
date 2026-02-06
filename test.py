import pytest

@pytest.fixture(scope="session")
def auth_headers():
    return {
        "Content-Type" : "application/json"
    }