import requests

base_url = "http://localhost:5000"

def get_api_data(endpoint, params=None):
    return requests.get(f"{base_url}{endpoint}", params=params)

def post_api_data(endpoint, data):
    return requests.post(f"{base_url}{endpoint}", json=data)

def patch_api_data(endpoint, data):
    return requests.patch(f"{base_url}{endpoint}", json=data)
