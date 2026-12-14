from flask import Blueprint, jsonify, request, g
from app.middleware import token_required
from app.db import get_db
from app.services.recipe_service import create_recipe_for_user, delete_recipe_for_user, get_recipe_count_for_user

recipes_bp = Blueprint("recipes", __name__)

def recipe_to_dict(row):
    return {
        "id": row["id"],
        "title": row["title"],
        "ingredients": row["ingredients"],
        "instructions": row["instructions"],
        "is_public": bool(row["is_public"]),
        # if you don't track owner/user in the table yet, you can just omit that field for now
    }


@recipes_bp.get("/recipes")
def list_recipes():
    rows = get_db().execute("SELECT * FROM recipes ORDER BY id").fetchall()
    return jsonify([recipe_to_dict(r) for r in rows])

@recipes_bp.get("/recipes/<int:recipe_id>")
def get_recipe(recipe_id):
    row = get_db().execute(
         "SELECT * FROM recipes WHERE id = ?", (recipe_id,)
         ).fetchone()
    if row is None:
        return jsonify({"error": "recipe not found"}), 404
    return jsonify(recipe_to_dict(row))


@recipes_bp.post("/recipes")
@token_required
def create_recipe(user_id, role):
    data = request.get_json(silent=True)
    if not data or not data.get("title") or not data.get("ingredients"):
        return jsonify({"error": "title and ingredients are required"}), 400

    try:
        row = create_recipe_for_user(user_id, data)
    except sqlite3.IntegrityError:
        return jsonify({"error": "a recipe with that title already exists"}), 409

    return jsonify(recipe_to_dict(row)), 201

   
@recipes_bp.patch("/recipes/<int:recipe_id>")
@token_required
def update_recipe(user_id, role, recipe_id):
    db = get_db()
    # 1️⃣ Load the recipe first
    row = db.execute(
        "SELECT * FROM recipes WHERE id = ?", (recipe_id,)
        ).fetchone()
    if row is None:
        return jsonify({"error": "recipe not found"}), 404
    # 2️⃣ Enforce ownership OR admin
    is_owner = str(row["owner_id"]) == str(user_id)
    is_admin = role == "admin"
        
    if not (is_owner or is_admin):
        return jsonify({"error": "forbidden: you do not own this recipe"}), 403
        
    # 3️⃣ Existing update logic (unchanged)
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "a JSON body is required"}), 400
        
    fields, values = [], []
    for column in ("title", "ingredients", "instructions"):
        if column in data:
            fields.append(f"{column} = ?")
            values.append(data[column])
        if "is_public" in data:
            fields.append("is_public = ?")
            values.append(1 if data["is_public"] else 0)
        if not fields:
            return jsonify({"error": "nothing to update"}), 400
        
        values.append(recipe_id)
        try:
            db.execute(
            f"UPDATE recipes SET {', '.join(fields)} WHERE id = ?", values
            )
            db.commit()
        except sqlite3.IntegrityError:
            return jsonify({"error": "a recipe with that title already exists"}), 409
        
        row = db.execute(
            "SELECT * FROM recipes WHERE id = ?", (recipe_id,)
            ).fetchone()
        return jsonify(recipe_to_dict(row))


@recipes_bp.delete("/recipes/<int:recipe_id>")
@token_required
def delete_recipe(user_id, role, recipe_id):
    result = delete_recipe_for_user(user_id, role, recipe_id)

    if result == "not_found":
        return jsonify({"error": "recipe not found"}), 404
    if result == "forbidden":
        return jsonify({"error": "forbidden: you do not own this recipe"}), 403

    # "deleted"
    return "", 204

@recipes_bp.get("/recipes/count")
@token_required
def get_recipe_count(user_id, role):
    count = get_recipe_count_for_user(user_id)
    return jsonify({"count": count}), 200
