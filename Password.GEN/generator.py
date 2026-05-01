import secrets
import string

from utils import validate_length

def generate_password(length: int = 12) -> str:
    """Generate a secure random password."""
    length = validate_length(length)
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation

    password_chars = [
        secrets.choice(lower),
        secrets.choice(upper),
        secrets.choice(digits),
        secrets.choice(symbols),
    ]

    all_chars = lower + upper + digits + symbols
    password_chars.extend(secrets.choice(all_chars) for _ in range(length - 4))
    secrets.SystemRandom().shuffle(password_chars)

    return "".join(password_chars)