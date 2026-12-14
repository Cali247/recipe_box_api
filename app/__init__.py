"""Recipe Box API — BE104 course skeleton.

A working Flask + SQLite CRUD API for recipes. It stores data perfectly —
and it trusts everyone. There is no authentication and no authorization yet.
That is the point: you will add both, lesson by lesson, in Units 2 and 3.
"""

import sqlite3
import os
import jwt


from flask import Flask, g, jsonify, request

from werkzeug.security import generate_password_hash, check_password_hash
from flask import request, jsonify
from flask import current_app
from config import Config, DevelopmentConfig, TestingConfig, ProductionConfig
from dotenv import load_dotenv
from app.routes.auth import auth_bp
from app.routes.recipes import recipes_bp
from app.db import get_db, init_db
from datetime import datetime, timedelta


from functools import wraps



def hash_password(plain_password: str) -> str:
    """Return a secure hash of the given plaintext password."""
    return generate_password_hash(plain_password, method="pbkdf2:sha256")


def verify_password(stored_hash: str, candidate_password: str) -> bool:
    """Return True if the candidate_password matches the stored hash."""
    return check_password_hash(stored_hash, candidate_password)

# then keep the rest: get_db, close_db, recipe routes, register, etc.

def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db

def recipe_to_dict(row):
        return {
            "id": row["id"],
            "title": row["title"],
            "ingredients": row["ingredients"],
            "instructions": row["instructions"],
            "is_public": bool(row["is_public"]),
        }

def create_app(config_name):
    app = Flask(__name__)

    config_map = {
        "development": DevelopmentConfig,
        "testing": TestingConfig,
        "production": ProductionConfig,
    }

    config_class = config_map.get(config_name, Config)
    config_obj = config_class()
    app.config.from_object(config_obj)
    with app.app_context():
            init_db(app)
    app.register_blueprint(auth_bp, url_prefix="")
    app.register_blueprint(recipes_bp, url_prefix="")
    
    
    @app.teardown_appcontext
    def close_db(exception):
        db = g.pop("db", None)
        if db is not None:
            db.close()

    @app.get("/")
    def hello():
        return jsonify({"message": "Recipe Box API", "recipes": "/recipes"})

    
    return app

# temporary: keep a global app so your current wsgi/imports still work

