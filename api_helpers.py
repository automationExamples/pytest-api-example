"""Small helper module to centralize HTTP calls used by the tests.

This thin wrapper keeps test code concise and centralizes the base URL
in one place. It intentionally does not do retries or special error
handling so failures surface directly during the test run.
"""

import requests


base_url = 'http://localhost:5000'


def get_api_data(endpoint, params=None):
    """Perform a GET request to the local API.

    Args:
        endpoint: API path starting with '/'
        params: optional dict of query parameters

    Returns:
        requests.Response
    """
    if params is None:
        params = {}
    response = requests.get(f'{base_url}{endpoint}', params=params)
    return response


def post_api_data(endpoint, data):
    """Perform a POST request with a JSON body."""
    response = requests.post(f'{base_url}{endpoint}', json=data)
    return response


def patch_api_data(endpoint, data):
    """Perform a PATCH request with a JSON body."""
    response = requests.patch(f'{base_url}{endpoint}', json=data)
    return response
import requests

base_url = 'http://localhost:5000'

# GET requests
def get_api_data(endpoint, params = {}):
"""Small helper module to centralize HTTP calls used by the tests.

This thin wrapper keeps test code concise and centralizes the base URL
in one place. It intentionally does not do retries or special error
handling so failures surface directly during the test run.
"""

import requests

base_url = 'http://localhost:5000'

def get_api_data(endpoint, params=None):
    """Perform a GET request to the local API.

    Args:
        endpoint: API path starting with '/'
        params: optional dict of query parameters

    Returns:
        requests.Response
    """
    if params is None:
        params = {}
    response = requests.get(f'{base_url}{endpoint}', params=params)
    return response

# POST requests
def post_api_data(endpoint, data):
    """Perform a POST request with a JSON body."""
    response = requests.post(f'{base_url}{endpoint}', json=data)
    return response

# PATCH requests
def patch_api_data(endpoint, data):
    """Perform a PATCH request with a JSON body."""
    response = requests.patch(f'{base_url}{endpoint}', json=data)
    return response