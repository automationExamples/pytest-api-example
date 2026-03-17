from copy import deepcopy

import pytest

import app as petstore_app


# Snapshot the app's in-memory data so each test can start from a known baseline.
INITIAL_PETS = deepcopy(petstore_app.pets)
INITIAL_ORDERS = deepcopy(petstore_app.orders)


@pytest.fixture(autouse=True)
def reset_test_data():
    # The API mutates module-level lists/dicts, so reset them around every test.
    petstore_app.pets[:] = deepcopy(INITIAL_PETS)
    petstore_app.orders.clear()
    petstore_app.orders.update(deepcopy(INITIAL_ORDERS))
    yield
    petstore_app.pets[:] = deepcopy(INITIAL_PETS)
    petstore_app.orders.clear()
    petstore_app.orders.update(deepcopy(INITIAL_ORDERS))


@pytest.fixture
def client():
    # Use Flask's in-process test client instead of requiring a separately running server.
    with petstore_app.app.test_client() as client:
        yield client
