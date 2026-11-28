import pytest
from registry.validators import validate_email, validate_password

@pytest.mark.parametrize("email", ["nikola", "@n.neychev@draftkings.com", " n.neychev@draftkings.com", 
                                   "n.neychev.draftkings.com", "n.neychev@", "n.neychev@draftkingscom", 
                                   "n.neychev@draftkings.", "n neychev@draftkings.com", ""])
def test_invalid_email_raises(email):
    with pytest.raises(ValueError, match="Invalid email!"):
        validate_email(email)

@pytest.mark.parametrize("email", ["n.neychev@draftkings.com", "niki2005!@draftkings.com"])
def test_valid_email_returns_value(email):
    assert validate_email(email) == email

@pytest.mark.parametrize("password, message", [
    ("Pa1!", "Password must be at least 8 characters!"),
    ("Pass12!", "Password must be at least 8 characters!"),
    ("PASSWORD1!", "Password needs a lowercase letter!"),
    ("password1!", "Password needs an uppercase letter!"),
    ("Password!", "Password needs a digit!"),
    ("Password123", "Password needs a special character!"),
    ("Password123! 123! Password", "Password can't contain white spaces!")
])
def test_invalid_passwords_raises(password, message):
       with pytest.raises(ValueError, match=message):
              validate_password(password)

@pytest.mark.parametrize("password", ["Draftkings123!", "!DraftKings123", "123!DraftKings", "123DraftKings321!", "Pass123!"])
def test_valid_password_returns_value(password):
     assert validate_password(password) == password