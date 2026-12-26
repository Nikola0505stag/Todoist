"""Reads and writes registered users in a JSON file."""

from pathlib import Path
import json

class UsersRepository:
    """Stores registered users as a JSON list in a file.

    The file is read fresh on every call, so it is always the
    single source of truth.
    """

    def __init__(self, file: str | Path):
        """Create a repository for the given users file.

        Args:
            file: Path to the JSON file. It doesn't need to exist yet.
        """
        self.file = Path(file)

    def load(self) -> list[dict]:
        """Return all registered users.

        Returns:
            A list of user dicts, or an empty list if the file is
            missing or empty.
        """
        if not self.file.exists():
            return []
        text = self.file.read_text(encoding="utf-8").strip()
        if not text:
            return []
        return json.loads(text)

    @staticmethod
    def _email_taken(users: list[dict], email: str) -> bool:
        """Return True if any user in the list has this email."""
        return any(user["email"] == email for user in users)

    def add(self, email: str, password: str) -> None:
        """Save a new user to the file.

        Creates the file and its folder if they don't exist yet.

        Args:
            email: The user's email.
            password: The user's password.

        Raises:
            ValueError: If the email is already registered.
        """
        users = self.load()
        if self._email_taken(users, email):
            raise ValueError("User with such email is already registered!")
        users.append({"email": email, "password": password})
        self.file.parent.mkdir(parents=True, exist_ok=True)
        with open(self.file, "w", encoding="utf-8") as f:
            json.dump(users, f, indent=4)
