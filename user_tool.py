import json
import requests

def fetch_user(user_id):
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as error:
        print("Could not fetch the user", error)
        return None
    return response.json()

def show_user(user):
    print(f"Name: {user['name']}")
    print(f"Email: {user['email']}")
    print(f"City: {user['address']['city']}")
    print(f"Company: {user['company']['name']}")

def save_user(user, filename):
    with open(filename, "w") as f:
        json.dump(user, f , indent=2)

def view_saved_user(filename):
    with open(filename) as f:
        print(f.read())

def view_saved_userr(filename):
    with open(filename) as f:
        saved = json.load(f)
        print(json.dumps(saved, indent=2))

user_id = input("Enter a user ID(1-10):")
user = fetch_user(user_id)

if user is not None:
    show_user(user)
    save = input("Do you want to save the user data to a file? (yes/no): ")
    if save.strip().lower() == "yes":
        save_user(user, f"user_{user_id}.json")
        view_saved_user(f"user_{user_id}.json")
        view_saved_userr(f"user_{user_id}.json")