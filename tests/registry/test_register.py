import pytest
from registry.register import Register

VALID_EMAIL = "n.neychev@draftkings.com"
VALID_PASSWORD = "Niki2005!"
FILE_NAME = "users.txt"

@pytest.fixture
def user():
    return Register(VALID_EMAIL, VALID_PASSWORD, FILE_NAME)

def test_init_stores_valid_data(user):
    assert user.email == VALID_EMAIL
    assert user.password == VALID_PASSWORD
    assert user.file == FILE_NAME

def test_init_invalid_email_raises():
    with pytest.raises(ValueError, match="Invalid email!"):
        Register("bademail", VALID_PASSWORD, FILE_NAME)

def test_init_invalid_password_raises():
    with pytest.raises(ValueError, match="Password must be at least 8 characters!"):
        Register(VALID_EMAIL, "pass", FILE_NAME)

def test_set_valid_email_updates(user):
    user.email = "new@abv.bg"
    assert user.email == "new@abv.bg"

def test_set_valid_password_updates(user):
    user.password = "Password123!"
    assert user.password == "Password123!"

def test_set_invalid_email_raises_and_keeps_old_value(user):
    with pytest.raises(ValueError, match="Invalid email!"):
        user.email = "bad"
    assert user.email == VALID_EMAIL

def test_set_invalid_password_raises_and_keeps_old_value(user):
    with pytest.raises(ValueError, match="Password must be at least 8 characters!"):
        user.password = "pass123"
    assert user.password == VALID_PASSWORD
