import sqlite3
import jwt

from flask import Blueprint, jsonify, request, current_app
from werkzeug.security import check_password_hash, generate_password_hash
from datetime import datetime, timedelta
from app.db import get_db
from app.middleware import token_required  # if you use it here
from app.services.auth_service import login_user, register_user

auth_bp = Blueprint("auth", __name__)

@auth_bp.post("/register")
def register():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "a JSON body is required"}), 400

    email = data.get("email")
    password = data.get("password")
    
    status, new_user_id = register_user(email,password)

    if status == "email_exists":
        return jsonify({"error": "an account with that email already exists"}), 409

    if status == "created":
        return jsonify({"id": new_user_id, "email": email}), 201

@auth_bp.post("/login")
def login():
    data = request.get_json(silent=True)
    
    if not data:
        return jsonify({"error": "a JSON body is required"}), 400
   
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "email and password are required"}), 400

    status, user = login_user(email, password)

    if status == "invalid_credentials":
        return jsonify({"error": "invalid credentials"}), 401

    if status == "ok":
    # Success: issue a signed JWT carrying the authenticated identity
       payload = {
            "sub": str(user["id"]),  # subject = user id as a string
            "role": user["role"],
            "exp": datetime.utcnow() + timedelta(hours=1),  # token expires in 1 hour
            }
       jwt_secret = current_app.config["JWT_SECRET"]
       token = jwt.encode(payload, jwt_secret, algorithm="HS256")
       
       return jsonify({
           "id": user["id"],
           "email": user["email"],
           "token": token,
           }), 200
