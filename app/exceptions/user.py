class UserAlreadyExistsError(Exception):
    """Raised when a user with the given email already exists."""
    pass


class InvalidCredentialsError(Exception):
    """Raised when email or password is incorrect."""
    pass


class UserNotFoundError(Exception):
    """Raised when a user cannot be found."""
    pass