from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token

auth_blueprint = Blueprint('auth', __name__)

@auth_blueprint.route("/login", methods=["POST"])
def login():
    username = request.json.get("username")
    password = request.json.get("password")
    if username == "admin" and password == "admin":
        token = create_access_token(identity=username)
        return jsonify(access_token=token)
    return jsonify({"msg": "Bad credentials"}), 401
