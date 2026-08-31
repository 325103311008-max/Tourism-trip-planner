from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash

from flask_jwt_extended import create_access_token

from database import db
from models import User


auth_bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/api/auth"
)


@auth_bp.route("/signup", methods=["POST"])
def signup():

    data = request.get_json()

    name = data.get("name")
    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    # Check required fields

    if not name or not username or not email or not password:
        return jsonify({
            "success": False,
            "error": "Name, username, email and password are required."
        }), 400

    # Check whether username already exists

    existing_username = User.query.filter_by(
        username=username
    ).first()

    if existing_username:
        return jsonify({
            "success": False,
            "error": "Username already exists."
        }), 409

    # Check whether email already exists

    existing_email = User.query.filter_by(
        email=email
    ).first()

    if existing_email:
        return jsonify({
            "success": False,
            "error": "Email already registered."
        }), 409

    # Hash password

    password_hash = generate_password_hash(password)

    # Create user

    user = User(
        name=name,
        username=username,
        email=email,
        password_hash=password_hash
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Account created successfully.",
        "user": user.to_dict()
    }), 201


@auth_bp.route("/login", methods=["POST"])
def login():

    data = request.get_json()

    login_value = data.get("login")
    password = data.get("password")

    if not login_value or not password:
        return jsonify({
            "success": False,
            "error": "Username/email and password are required."
        }), 400

    # Find user using either username or email

    user = User.query.filter(
        (User.username == login_value) |
        (User.email == login_value)
    ).first()

    if not user:
        return jsonify({
            "success": False,
            "error": "Invalid username/email or password."
        }), 401

    # Check password

    if not check_password_hash(
        user.password_hash,
        password
    ):
        return jsonify({
            "success": False,
            "error": "Invalid username/email or password."
        }), 401

    access_token = create_access_token(
    identity=str(user.id)
    )

    return jsonify({
    "success": True,
    "message": "Login successful.",
    "access_token": access_token,
    "user": user.to_dict()
}), 200