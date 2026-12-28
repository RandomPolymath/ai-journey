import json


def save_user(user, filename):
    with open(filename, "w") as f:
        json.dump(user, f, indent=2)


def print_saved_file(filename):
    with open(filename) as f:
        print(f.read())