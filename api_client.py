import requests
from config import API_URL


def safe_post(endpoint, payload):
    try:
        res = requests.post(f"{API_URL}{endpoint}", json=payload, timeout=10)
        return safe_response(res)
    except Exception as e:
        return {"error": str(e)}


def safe_get(endpoint, params=None):
    try:
        res = requests.get(f"{API_URL}{endpoint}", params=params, timeout=10)
        return safe_response(res)
    except Exception as e:
        return {"error": str(e)}


def safe_response(res):
    try:
        if res.status_code != 200:
            return {
                "error": f"HTTP {res.status_code}",
                "detail": res.text
            }

        return res.json()

    except Exception:
        return {
            "error": "Invalid JSON from server",
            "detail": res.text
        }