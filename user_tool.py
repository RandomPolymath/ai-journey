from api import fetch_user, fetch_all_users
from storage import save_user, print_saved_file


def show_user(user):
    print(f"Name: {user['name']}")
    print(f"Email: {user['email']}")
    print(f"City: {user['address']['city']}")
    print(f"Company: {user['company']['name']}")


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


def main():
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


if __name__ == "__main__":
    main()