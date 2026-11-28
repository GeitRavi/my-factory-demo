"""Sample module for the AI factory demo: Indian mobile number validation."""
import re

_PATTERN = re.compile(r"^(?:\+91|91|0)?[6-9]\d{9}$")


def is_valid_indian_mobile(number: str) -> bool:
    """Return True if `number` is a valid Indian mobile number.

    Accepts an optional +91 / 91 / 0 prefix and ignores spaces and dashes.
    """
    if not isinstance(number, str):
        return False
    cleaned = re.sub(r"[\s\-]", "", number)
    return bool(_PATTERN.match(cleaned))
