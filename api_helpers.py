import os
import requests

base_url = 'http://127.0.0.1:5000'

# Get API token from environment
API_TOKEN = os.getenv('API_TOKEN')

def _add_auth_header(headers):
    if API_TOKEN:
        headers['Authorization'] = f'Bearer {API_TOKEN}'
    return headers

# GET requests
def get_api_data(endpoint, params=None, headers=None):
    if params is None:
        params = {}
    if headers is None:
        headers = {
            "Accept": "application/json",
            "User-Agent": "pytest-client"  
        }
    headers = _add_auth_header(headers)
    response = requests.get(f'{base_url}{endpoint}', params=params, headers=headers)
    return response

# POST requests
def post_api_data(endpoint, data, headers=None):
    if headers is None:
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
            "User-Agent": "pytest-client"  
        }
    headers = _add_auth_header(headers)
    response = requests.post(f'{base_url}{endpoint}', json=data, headers=headers)
    return response

# PATCH requests
def patch_api_data(endpoint, data, headers=None):
    if headers is None:
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
            "User-Agent": "pytest-client"  
        }
    headers = _add_auth_header(headers)
    response = requests.patch(f'{base_url}{endpoint}', json=data, headers=headers)
    return response
