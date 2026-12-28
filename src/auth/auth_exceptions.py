"""Exceptions for login and registration errors."""

class AuthException(Exception):
    """Base class for all login and registration errors."""

    default_message = "Authentication failed!"

    def __init__(self, message: str | None = None):
        super().__init__(message or self.default_message)


class IncorrectPasswordException(AuthException):
    """Exception raised when the password doesn't match the register user with the given email."""

    default_message = "Incorrect password!"

class UserNotFoundException(AuthException):
    """Exception raised when no user is registered with this email."""

    default_message = "No user with this email!"
