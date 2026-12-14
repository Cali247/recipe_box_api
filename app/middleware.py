import os
import jwt


from flask import Flask, g, jsonify, request
from werkzeug.security import generate_password_hash, check_password_hash
from flask import request, jsonify
from flask import current_app
from functools import wraps
from dotenv import load_dotenv


def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            return jsonify({"error": "Authentication required"}), 401

        token = auth_header.split(" ", 1)[1]

        
        # get the secret from Flask config
        jwt_secret = current_app.config["JWT_SECRET"]
        
        try:
            claims = jwt.decode(token, jwt_secret, algorithms=["HS256"])
        except jwt.ExpiredSignatureError:
            return jsonify({"error": "Token expired, please log in again"}), 401
        except jwt.InvalidTokenError:
            return jsonify({"error": "Invalid token"}), 401

        user_id = claims.get("sub")
        role = claims.get("role", "user")

        if user_id is None:
            return jsonify({"error": "Invalid token: missing subject"}), 401

        # pass user_id and role into the route
        return f(user_id, role, *args, **kwargs)

    return decorated