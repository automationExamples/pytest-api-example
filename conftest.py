"""Pytest configuration and shared fixtures for the test suite.

This module exposes an autouse fixture that attempts to reset the API
server state before each test by calling the test-only endpoint.

If the server is not running when the fixture executes, the call is
silently ignored — subsequent API calls in tests will fail clearly.
"""

import requests
import pytest


@pytest.fixture(autouse=True)
def reset_server_state():
    """Reset the Flask app in-memory data before each test by calling the test-only endpoint.

    The fixture is autouse to keep each test isolated when they rely on
    a shared in-memory store. It is intentionally simple; in larger
    projects you might prefer test-scoped containers or direct data
    manipulation instead of HTTP reset calls.
    """
    try:
        requests.post('http://localhost:5000/__test/reset', timeout=2)
    except Exception:
        # If server isn't running, tests will fail later; ignore here
        pass
    yield