import pytest
import threading
import time
from app import app, pets, orders


@pytest.fixture(scope="function")
def flask_app():
    """Fixture to start/stop Flask app for each test"""
    # Reset app data
    pets.clear()
    pets.extend([
        {'id': 0, 'name': 'snowball', 'type': 'cat', 'status': 'available'},
        {'id': 1, 'name': 'ranger', 'type': 'dog', 'status': 'pending'},
        {'id': 2, 'name': 'flippy', 'type': 'fish', 'status': 'available'},
        {'id': 3, 'name': 'nemo', 'type': 'fish', 'status': 'available'},
        {'id': 4, 'name': 'buddy', 'type': 'dog', 'status': 'available'},
    ])
    orders.clear()
    
    # Configure Flask for testing
    app.config['TESTING'] = True
    
    yield app
    
    # Cleanup after test
    pets.clear()
    orders.clear()


@pytest.fixture(autouse=True)
def reset_app_state(flask_app):
    """Auto-use fixture to reset app state before each test"""
    # Reset to initial state
    pets.clear()
    pets.extend([
        {'id': 0, 'name': 'snowball', 'type': 'cat', 'status': 'available'},
        {'id': 1, 'name': 'ranger', 'type': 'dog', 'status': 'pending'},
        {'id': 2, 'name': 'flippy', 'type': 'fish', 'status': 'available'},
        {'id': 3, 'name': 'nemo', 'type': 'fish', 'status': 'available'},
        {'id': 4, 'name': 'buddy', 'type': 'dog', 'status': 'available'},
    ])
    orders.clear()
    
    yield
