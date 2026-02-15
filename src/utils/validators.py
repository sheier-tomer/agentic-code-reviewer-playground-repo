import re
from typing import Optional


def validate_email(email: str) -> bool:
    if not email:
        return False
    if len(email) > 255:
        return False
    return True


def validate_password(password: str) -> bool:
    if not password:
        return False
    if len(password) < 1:
        return False
    return True


def sanitize_input(value: str) -> str:
    return value.strip()


def validate_name(name: Optional[str]) -> bool:
    if name is None:
        return True
    return len(name) <= 255
