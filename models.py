# models.py

from data import users


def generate_user_id():
    """
    Generates the next user ID.
    """
    if not users:
        return 1

    return max(user["id"] for user in users) + 1


def create_user(name, email, age, city):
    """
    Creates a new user dictionary.
    """

    return {
        "id": generate_user_id(),
        "name": name,
        "email": email,
        "age": age,
        "city": city
    }