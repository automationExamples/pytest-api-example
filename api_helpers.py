import requests

base_url = 'http://127.0.0.1:5000'  # or 5001 if you moved it


# GET
def get_api_data(endpoint, params=None):
    if params is None:
        params = {}
    response = requests.get(f'{base_url}{endpoint}', params=params)
    return response


# POST
def post_api_data(endpoint, data):
    response = requests.post(f'{base_url}{endpoint}', json=data)
    return response


# PATCH
def patch_api_data(endpoint, data):
    response = requests.patch(f'{base_url}{endpoint}', json=data)
    return response