import string

def validate_length(length: int) -> int:
    """Validate password length and raise if invalid."""
    if length < 4:
        raise ValueError("Password length must be at least 4.")
    return length


def get_default_charset() -> str:
    """Return the default password character set."""
    return string.ascii_lowercase + string.ascii_uppercase + string.digits + string.punctuation
