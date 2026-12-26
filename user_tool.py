# import json
# import requests

# def fetch_user(user_id):
#     url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
#     try:
#         response = requests.get(url, timeout=10)
#         response.raise_for_status()
#     except requests.exceptions.RequestException as error:
#         print("Could not fetch the user", error)
#         return None
#     return response.json()


# def show_user(user):
#     print(f"Name: {user['name']}")
#     print(f"Email: {user['email']}")
#     print(f"City: {user['address']['city']}")
#     print(f"Company: {user['company']['name']}")

# def save_user(user, filename):
#     with open(filename, "w") as f:
#         json.dump(user, f , indent=2)

# def view_saved_user(filename):
#     with open(filename) as f:
#         print(f.read())

# # def view_saved_userr(filename):
# #     with open(filename) as f:
# #         saved = json.load(f)
# #         print(json.dumps(saved, indent=2))

# # user_id = input("Enter a user ID(1-10):")
# # user = fetch_user(user_id)

# # if user is not None:
# #     show_user(user)
# #     save = input("Do you want to save the user data to a file? (yes/no): ")
# #     if save.strip().lower() == "yes":
# #         save_user(user, f"user_{user_id}.json")
# #         view_saved_user(f"user_{user_id}.json")
# #         # view_saved_userr(f"user_{user_id}.json")


# def fetch_all_users():
#     url = "https://jsonplaceholder.typicode.com/users"
#     try:
#         response = requests.get(url, timeout=10)
#         response.raise_for_status()
#     except requests.exceptions.RequestException as error:
#         print("Could not fetch the users", error)
#         return None
#     return response.json()

# def lookup_user():
#     user_id = input("Enter a user ID (1-10): ").strip()
#     if not user_id.isdigit() or not (1 <= int(user_id) <= 10):
#         print("Invalid user ID. Please enter a number between 1 and 10.")
#         return
#     user = fetch_user(user_id)
#     if user is None:
#         return
#     #     return None
#     # return fetch_user(user_id)
    
#     show_user(user)
#     save = input("Save to a file? (yes/no): ")
#     if save.strip().lower() == "yes":
#         filename = f"user_{user_id}.json"
#         save_user(user, filename)
#         view_saved_user(filename)

# def list_users():
#     users = fetch_all_users()
#     if users is None:
#         return
#     for user in users:
#         print(f"{user['id']} - {user['name']} - {user['city']}")

# while True:
#     print("\n1) Look up a user by ID")
#     print("2) List all users")
#     print("3) Quit")
#     choice = input("Choose 1, 2 or 3: ").strip()

#     if choice == "1":
#         lookup_user()
#     elif choice == "2":
#         list_users()
#     elif choice == "3":
#         print("Goodbye")
#         break
#     else:
#         print("Please enter 1, 2 or 3.")

import json
import requests


def fetch_user(user_id):
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as error:
        print("Could not fetch the user:", error)
        return None
    return response.json()


def fetch_all_users():
    url = "https://jsonplaceholder.typicode.com/users"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as error:
        print("Could not fetch the users:", error)
        return None
    return response.json()


def show_user(user):
    print(f"Name: {user['name']}")
    print(f"Email: {user['email']}")
    print(f"City: {user['address']['city']}")
    print(f"Company: {user['company']['name']}")


def save_user(user, filename):
    with open(filename, "w") as f:
        json.dump(user, f, indent=2)


def print_saved_file(filename):
    with open(filename) as f:
        print(f.read())


def lookup_user():
    user_id = input("Enter a user ID (1-10): ").strip()

    if not user_id.isdigit() or not (1 <= int(user_id) <= 10):
        print("Invalid user ID. Please enter a number between 1 and 10.")
        return

    user = fetch_user(user_id)
    if user is None:
        return

    show_user(user)
    save = input("Save to a file? (yes/no): ")
    if save.strip().lower() == "yes":
        filename = f"user_{user_id}.json"
        save_user(user, filename)
        print_saved_file(filename)


def list_users():
    users = fetch_all_users()
    if users is None:
        return
    for user in users:
        print(f"{user['id']} - {user['name']} - {user['address']['city']}")


while True:
    print("\n1) Look up a user by ID")
    print("2) List all users")
    print("3) Quit")
    choice = input("Choose 1, 2 or 3: ").strip()

    if choice == "1":
        lookup_user()
    elif choice == "2":
        list_users()
    elif choice == "3":
        print("Goodbye")
        break
    else:
        print("Please enter 1, 2 or 3.")