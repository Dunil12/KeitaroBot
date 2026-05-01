import secrets
import string

_LOWERCASE = string.ascii_lowercase
_UPPERCASE = string.ascii_uppercase
_DIGITS = string.digits
_SPECIAL = "!@#$%^&*"
_ALL = _LOWERCASE + _UPPERCASE + _DIGITS + _SPECIAL


def generate_password(length: int = 12) -> str:
    rng = secrets.SystemRandom()

    chars = [
        secrets.choice(_LOWERCASE),
        secrets.choice(_UPPERCASE),
        secrets.choice(_DIGITS),
        secrets.choice(_SPECIAL),
    ]

    chars += [secrets.choice(_ALL) for _ in range(length - 4)]

    rng.shuffle(chars)
    return "".join(chars)
