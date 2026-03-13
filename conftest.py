"""
Pytest configuration and fixtures for API testing.

This module provides:
- Test data isolation to ensure clean state between tests
- Flask test client for in-process testing
"""

from copy import deepcopy
import pytest
import app as petstore_app


# Snapshot the app's in-memory data so each test starts from a known baseline
INITIAL_PETS = deepcopy(petstore_app.pets)
INITIAL_ORDERS = deepcopy(petstore_app.orders)


@pytest.fixture(autouse=True)
def reset_test_data():
    """
    Reset API's in-memory data before and after each test.
    
    This ensures test isolation - one test's modifications don't affect others.
    """
    # Reset before test
    petstore_app.pets[:] = deepcopy(INITIAL_PETS)
    petstore_app.orders.clear()
    petstore_app.orders.update(deepcopy(INITIAL_ORDERS))
    
    yield
    
    # Reset after test
    petstore_app.pets[:] = deepcopy(INITIAL_PETS)
    petstore_app.orders.clear()
    petstore_app.orders.update(deepcopy(INITIAL_ORDERS))


@pytest.fixture
def client():
    """
    Provide a Flask test client for in-process API testing.
    
    This avoids needing a separate running server and provides faster tests.
    """
    petstore_app.app.config['TESTING'] = True
    with petstore_app.app.test_client() as test_client:
        yield test_client
