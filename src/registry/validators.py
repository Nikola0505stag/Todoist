import re
EMAIL_REGEX = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")

def validate_email(value: str) -> str:
    """ Function to validate the email

    Used in the register.py class for validating
    """

    if EMAIL_REGEX.fullmatch(value):
        return value
    raise ValueError("Invalid email!")

def validate_password(value: str) -> str:
    if len(value) < 8:
        raise ValueError("Password must be at least 8 characters!")
    if not re.search(r"[a-z]", value):
        raise ValueError("Password needs a lowercase letter!")
    if not re.search(r"[A-Z]", value):
        raise ValueError("Password needs an uppercase letter!")
    if not re.search(r"\d", value):
        raise ValueError("Password needs a digit!")
    if not re.search(r"[^\w\s]", value):
        raise ValueError("Password needs a special character!")
    if re.search(r"\s", value):
        raise ValueError("Password can't contain white spaces!")
    return value
