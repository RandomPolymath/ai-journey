import json
from storage import save_user, print_saved_file


# Save a user into a temporary folder, read the file back,
# and check that what comes out equals what went in (a "round trip").
def test_save_user_writes_readable_json(tmp_path):
    user = {"id": 3, "name": "Clementine Bauch", "address": {"city": "McKenziehaven"}}
    file_path = tmp_path / "user_3.json"

    save_user(user, file_path)

    with open(file_path) as f:
        loaded = json.load(f)
    assert loaded == user

def test_print_saved_file_shows_the_contents(tmp_path, capsys):
    user = {"id": 3, "name": "Clementine Bauch", "address": {"city": "McKenziehaven"}}
    file_path = tmp_path / "user_3.json"

    save_user(user, file_path)
    print_saved_file(file_path)

    captured = capsys.readouterr()
    assert captured.out.strip() == json.dumps(user, indent=2)