import pytest

@pytest.fixture
def order_payload():
    return {
        "status": "available"
    }
@pytest.fixture
def create_payload():
    return {
        "pet_id": 1,
    }