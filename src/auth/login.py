"""Login of registered users with email and password."""

from .validators import validate_email, validate_password
from .auth_exceptions import IncorrectPasswordException, UserNotFoundException

class Login:
    """Logs in a registered user with email and password.

    The email and password are validated whenever they are set,
    including in the constructor.
    """

    def __init__(self, email, password):
        """Create a login attempt with validated data.

        Args:
            email: The user's email.
            password: The user's password.

        Raises:
            ValueError: If the email or password is invalid.
        """
        self.email = email
        self.password = password
        self.logged_in_user: str | None = None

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

    @staticmethod
    def _check_account_exists_and_password_is_valid(users: list[dict], email, password) -> str:
        """Check the email and password against the registered users.

        Returns:
            The email if both match.

        Raises:
            UserNotFoundException: If the email is not registered.
            IncorrectPasswordException: If the password is wrong.
        """
        for user in users:
            if user.get("email") == email:
                if user.get("password") == password:
                    return email
                raise IncorrectPasswordException()
        raise UserNotFoundException()

    def login(self, users: list[dict]) -> None:
        """Log the user in and store their email in logged_in_user.

        Args:
            users: The registered users, as returned by UsersRepository.load().

        Raises:
            UserNotFoundException: If the email is not registered.
            IncorrectPasswordException: If the password is wrong.
        """
        self.logged_in_user = Login._check_account_exists_and_password_is_valid(users, self.email, self.password)
