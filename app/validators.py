import re
from app.exceptions import ValidationError


def validate_email(email: str) -> str:
    email_pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    if not re.match(email_pattern, email):
        raise ValidationError("Invalid email format")
    return email


def validate_password(password: str) -> str:
    from app.config import PASSWORD_MIN_LENGTH
    
    if len(password) < PASSWORD_MIN_LENGTH:
        raise ValidationError(
            f"Password must be at least {PASSWORD_MIN_LENGTH} characters long"
        )
    if not any(char.isupper() for char in password):
        raise ValidationError(
            "Password must contain at least one uppercase letter"
        )
    if not any(char.isdigit() for char in password):
        raise ValidationError(
            "Password must contain at least one digit"
        )
    return password


def validate_non_empty_string(value: str, field_name: str = "Field") -> str:
    if not value or not value.strip():
        raise ValidationError(f"{field_name} cannot be empty or whitespace")
    return value
