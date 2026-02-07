import requests

# Default base URL for real HTTP requests (used if Flask app isn't importable)
base_url = 'http://127.0.0.1:5001'

# If the Flask app is available in the same process, prefer the test client
USE_TEST_CLIENT = False
try:
    from app import app as _flask_app
    _client = _flask_app.test_client()
    USE_TEST_CLIENT = True
except Exception:
    _client = None


class _WrappedResponse:
    """Minimal wrapper so tests can call .status_code and .json() like requests.Response."""
    def __init__(self, resp):
        self._resp = resp
        self.status_code = resp.status_code
        self.headers = getattr(resp, 'headers', {})
        try:
            # werkzeug / flask response
            self.text = resp.get_data(as_text=True)
        except Exception:
            self.text = getattr(resp, 'text', '')

    def json(self):
        # Try Flask response JSON first, then requests
        try:
            return self._resp.get_json()
        except Exception:
            try:
                return self._resp.json()
            except Exception:
                return None


# GET requests
def get_api_data(endpoint, params = {}):
    if USE_TEST_CLIENT:
        resp = _client.get(endpoint, query_string=params)
        return _WrappedResponse(resp)
    response = requests.get(f'{base_url}{endpoint}', params=params)
    return response


# POST requests
def post_api_data(endpoint, data):
    if USE_TEST_CLIENT:
        resp = _client.post(endpoint, json=data)
        return _WrappedResponse(resp)
    response = requests.post(f'{base_url}{endpoint}', json=data)
    return response


# PATCH requests
def patch_api_data(endpoint, data):
    if USE_TEST_CLIENT:
        resp = _client.patch(endpoint, json=data)
        return _WrappedResponse(resp)
    response = requests.patch(f'{base_url}{endpoint}', json=data)
    return response