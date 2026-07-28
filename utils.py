# utils.py

import re
from data import users


def validate_email(email):
    """
    Validate email format.
    """

    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    return re.match(pattern, email)


def email_exists(email):
    """
    Check whether an email already exists.
    """

    for user in users:
        if user["email"].lower() == email.lower():
            return True

    return False


def validate_user_data(data):
    """
    Validate incoming JSON data.
    """

    required_fields = ["name", "email", "age", "city"]

    for field in required_fields:
        if field not in data:
            return False, f"{field} is required."

    if not data["name"].strip():
        return False, "Name cannot be empty."

    if not validate_email(data["email"]):
        return False, "Invalid email format."

    if email_exists(data["email"]):
        return False, "Email already exists."

    if not isinstance(data["age"], int):
        return False, "Age must be an integer."

    if data["age"] <= 0:
        return False, "Age must be greater than zero."

    if not data["city"].strip():
        return False, "City cannot be empty."

    return True, "Validation Successful"