import sqlite3
from app.db import get_db
from werkzeug.security import check_password_hash, generate_password_hash

def register_user(email, password):
    password_hash = generate_password_hash(password, method="pbkdf2:sha256")
    db = get_db()
    try:
        cur = db.execute(
            "INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)",
            (email, email, password_hash),
            )
        db.commit()

    except sqlite3.IntegrityError:
        return "email_exists", None
    
    return "created", cur.lastrowid

def login_user(email, password):
    db = get_db()

    user = db.execute(
         "SELECT id, email, password_hash, role FROM users WHERE email = ?",
         (email,),).fetchone()
    
    # Generic authentication failure: same response for "no such email" and "wrong password"
    if user is None or not check_password_hash(user["password_hash"], password):
        return "invalid_credentials", None
    
    else:
        return "ok", user