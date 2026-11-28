from .validators import validate_email, validate_password

class Register:
    
    def __init__(self, email: str, password: str, file: str):
        """ Stores the data for registering.
         
        Email and password required to register user. 
        They are registered into file so their data is saved there.
        """
        self.email = email
        self.password = password
        self.file = file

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
        
    
