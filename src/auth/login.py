from .validators import validate_email, validate_password

class Login:
    def __init__(self, email, password):
        self.email = email
        self.password = password
        self.logged_in_user: str | None = None

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, value: str) -> None:
        self._email = validate_email(value)

    @property
    def password(self) -> str:
        return self._password

    @password.setter
    def password(self, value: str) -> None:
        self._password = validate_password(value)

    @staticmethod
    def _check_account_exists_and_password_is_valid(users: list[dict], email, password) -> bool:
        for user in users:
            if user.get("email") == email:
                if user.get("password") == password:
                    return True
                else:
                    raise ValueError("Incorrect password!")

        return False

    def login(self, users: list[dict]) -> None:
        if Login._check_account_exists_and_password_is_valid(users, self.email, self.password):
            self.logged_in_user = self.email
            return
        raise ValueError("Invalid login details, can't log in!")
