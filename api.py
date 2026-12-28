import requests

BASE_URL = "https://jsonplaceholder.typicode.com/users"


def fetch_user(user_id):
    url = f"{BASE_URL}/{user_id}"
    # move the rest of your fetch_user code here (try/except, return None, return response.json())
    # url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
    except requests.exceptions.RequestException as error:
            print("Could not fetch the user:", error)
            return None
    return response.json()


def fetch_all_users():
    # move your fetch_all_users code here, but use BASE_URL as the url
    url = BASE_URL
    try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
    except requests.exceptions.RequestException as error:
            print("Could not fetch the users:", error)
            return None
    return response.json()