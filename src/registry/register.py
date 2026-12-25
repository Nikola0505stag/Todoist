"""Registration of new users with validated email and password."""
from .validators import validate_email, validate_password

class Register:
    """
    Holds the data for one user registration.

    The email and password are validated whenever they are set,
    including in the constructor, so the object is never invalid.
    """
    
    def __init__(self, email: str, password: str, file: str):
        """Create a registration with validated data.

        Args:
            email: The user's email.
            password: The user's password.
            file: Path to the JSON file where users are stored.

        Raises:
            ValueError: If the email or password is invalid.
        """
        self.email = email
        self.password = password
        self.file = file

    @property
    def email(self) -> str:
        """The user's email, validated on every assignment."""
        return self._email

    @email.setter
    def email(self, value: str) -> None:
        self._email = validate_email(value)

    @property
    def password(self) -> str:
        """The user's password, validated on every assignment."""
        return self._password

    @password.setter
    def password(self, value: str) -> None:
        self._password = validate_password(value)
