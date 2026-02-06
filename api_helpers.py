import requests

#base_url = 'http://localhost:5000'

base_url = 'http://127.0.0.1:5000'

# GET requests
def get_api_data(endpoint, params = {}):
    response = requests.get(f'{base_url}{endpoint}', params=params)
    return response

# POST requests
def post_api_data(endpoint, data):
    response = requests.post(f'{base_url}{endpoint}', json=data)
    return response

# PATCH requests
def patch_api_data(endpoint, data):
    response = requests.patch(f'{base_url}{endpoint}', json=data)
    return response
#Added by Rakesh
def get_api_data(endpoint, params = {}):
    url = f'{base_url}{endpoint}'
    response = requests.get(url, params=params)
    print("\nGET:", url)
    print("STATUS:", response.status_code)
    print("BODY:", response.text)
    return response
