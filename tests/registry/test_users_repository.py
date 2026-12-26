import pytest
import json
from registry.users_repository import UsersRepository

@pytest.fixture
def repo(tmp_path):
    return UsersRepository(tmp_path / "users.json")

def test_init_converts_str_to_path(tmp_path):
    repo = UsersRepository(str(tmp_path / "users.json"))
    assert repo.file == tmp_path / "users.json"

def test_load_returns_empty_list_when_the_file_is_not_created(repo):
    users = repo.load()
    assert users == []

def test_load_returns_empty_list_when_the_file_is_empty(repo):
    repo.file.write_text("")
    users = repo.load()
    assert users == []

def test_load_returns_empty_list_when_the_file_is_blank(repo):
    repo.file.write_text("\t    \n")
    users = repo.load()
    assert users == []

def test_load_returns_the_right_data_when_the_file_is_not_empty(repo):
    users = [{"email": "user1@example.com", "password": "password1"},
             {"email": "user2@example.com", "password": "password2"}]
    users_json = json.dumps(users)
    repo.file.write_text(users_json)

    users_output = repo.load()
    assert users_output[0]["email"] == "user1@example.com"
    assert users_output[0]["password"] == "password1"
    assert users_output[1]["email"] == "user2@example.com"
    assert users_output[1]["password"] == "password2"

def test_load_returns_empty_list_when_the_file_has_empty_list(repo):
    repo.file.write_text("[]")
    assert repo.load() == []

@pytest.mark.parametrize("data", [
    {},                                                         # not a list
    ["x"],                                                      # item not a dict
    [{"email": "email1"}],                                      # password missing
    [{"email": "a@b.com", "password": "x", "age": 1},           # extra field in the first user
     {"email": "c@d.com", "password": "y"}],
    [{"email": 5, "password": "password"}],                     # email is not a string
    [{"email": "a@b.com", "password": 5}],                      # password is not a string
])
def test_load_invalid_data_raises(repo, data):
    repo.file.write_text(json.dumps(data))
    with pytest.raises(ValueError):
        repo.load()

def test_load_invalid_json_raises(repo):
    repo.file.write_text("{not json")
    with pytest.raises(json.JSONDecodeError):
        repo.load()

def test_add_raises_when_the_email_is_already_registered(repo):
    users = [{"email": "user1@example.com", "password": "password1"}]
    repo.file.write_text(json.dumps(users))
    with pytest.raises(ValueError):
        repo.add("user1@example.com", "password1")

def test_add_adds_the_data_into_the_file(repo):
    users = [{"email": "user1@example.com", "password": "password1"}]
    repo.file.write_text(json.dumps(users))
    repo.add("user2@example.com", "password2")
    users = repo.load()
    assert users == [{"email": "user1@example.com", "password": "password1"}, 
                     {"email": "user2@example.com", "password": "password2"}]

def test_add_creates_the_file_when_it_does_not_exist(repo):
    repo.add("user1@example.com", "password1")
    assert repo.load() == [{"email": "user1@example.com", "password": "password1"}]

def test_add_creates_the_missing_folder(tmp_path):
    repo = UsersRepository(tmp_path / "data" / "users.json")
    repo.add("user1@example.com", "password1")
    assert repo.file.exists()
