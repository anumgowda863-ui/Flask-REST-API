# routes.py

from flask import Blueprint, request, jsonify

from data import users
from models import create_user
from utils import validate_user_data, validate_email

# Create Blueprint
user_routes = Blueprint("user_routes", __name__)

# ---------------------------------------------------
# GET ALL USERS
# ---------------------------------------------------
@user_routes.route("/users", methods=["GET"])
def get_users():
    return jsonify(users), 200


# ---------------------------------------------------
# GET USER BY ID
# ---------------------------------------------------
@user_routes.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):

    for user in users:
        if user["id"] == user_id:
            return jsonify(user), 200

    return jsonify({
        "message": "User not found."
    }), 404


# ---------------------------------------------------
# CREATE NEW USER
# ---------------------------------------------------
@user_routes.route("/users", methods=["POST"])
def add_user():

    data = request.get_json()

    if not data:
        return jsonify({
            "message": "Request body must be JSON."
        }), 400

    valid, message = validate_user_data(data)

    if not valid:
        return jsonify({
            "message": message
        }), 400

    new_user = create_user(
        data["name"],
        data["email"],
        data["age"],
        data["city"]
    )

    users.append(new_user)

    return jsonify({
        "message": "User created successfully.",
        "user": new_user
    }), 201


# ---------------------------------------------------
# UPDATE USER
# ---------------------------------------------------
@user_routes.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):

    data = request.get_json()

    if not data:
        return jsonify({
            "message": "Request body must be JSON."
        }), 400

    for user in users:

        if user["id"] == user_id:

            if "name" in data:
                user["name"] = data["name"]

            if "email" in data:

                if not validate_email(data["email"]):
                    return jsonify({
                        "message": "Invalid email."
                    }), 400

                user["email"] = data["email"]

            if "age" in data:
                user["age"] = data["age"]

            if "city" in data:
                user["city"] = data["city"]

            return jsonify({
                "message": "User updated successfully.",
                "user": user
            }), 200

    return jsonify({
        "message": "User not found."
    }), 404


# ---------------------------------------------------
# DELETE USER
# ---------------------------------------------------
@user_routes.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):

    for user in users:

        if user["id"] == user_id:

            users.remove(user)

            return jsonify({
                "message": "User deleted successfully."
            }), 200

    return jsonify({
        "message": "User not found."
    }), 404