import math
import string

def evaluate_strength(password: str) -> tuple[int, str]:
    """Evaluate password strength and return a score plus category."""
    if not password:
        return 0, "Very Weak"

    pool = 0
    if any(c.islower() for c in password):
        pool += len(string.ascii_lowercase)
    if any(c.isupper() for c in password):
        pool += len(string.ascii_uppercase)
    if any(c.isdigit() for c in password):
        pool += len(string.digits)
    if any(c in string.punctuation for c in password):
        pool += len(string.punctuation)

    entropy = math.log2(pool) * len(password) if pool > 0 else 0
    score = min(100, int(entropy * 2))

    if score < 30:
        category = "Very Weak"
    elif score < 50:
        category = "Weak"
    elif score < 70:
        category = "Moderate"
    elif score < 90:
        category = "Strong"
    else:
        category = "Very Strong"

    return score, category
