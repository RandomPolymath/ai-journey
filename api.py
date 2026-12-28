import requests

BASE_URL = "https://jsonplaceholder.typicode.com/users"


def _get(url, what="data"):
    """Send a GET request and return the parsed JSON, or None if it fails."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as error:
        print(f"Could not fetch {what}:", error)
        return None
    return response.json()


def fetch_user(user_id):
    return _get(f"{BASE_URL}/{user_id}", what="the user")


def fetch_all_users():
    return _get(BASE_URL, what="the users")