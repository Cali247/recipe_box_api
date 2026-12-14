from app.db import get_db

def create_recipe_for_user(user_id, data):
    db = get_db()
    # copy the body from your existing helper here
    cur = db.execute(
        "INSERT INTO recipes (title, ingredients, instructions, is_public, owner_id)"
        " VALUES (?, ?, ?, ?, ?)",
        (
            data["title"],
            data["ingredients"],
            data.get("instructions", ""),
            1 if data.get("is_public", True) else 0,
            user_id,
            ),
        )
    db.commit()
    row = db.execute(
        "SELECT * FROM recipes WHERE id = ?", (cur.lastrowid,)
        ).fetchone()
    return row

def delete_recipe_for_user(user_id, role, recipe_id):
    db = get_db()

    row = db.execute(
        "SELECT * FROM recipes WHERE id = ?", (recipe_id,)
    ).fetchone()
    if row is None:
        return "not_found"

    is_owner = str(row["owner_id"]) == str(user_id)
    is_admin = role == "admin"

    if not (is_owner or is_admin):
        return "forbidden"

    cur = db.execute("DELETE FROM recipes WHERE id = ?", (recipe_id,))
    db.commit()

    if cur.rowcount == 0:
        return "not_found"

    return "deleted"

def get_recipe_count_for_user(user_id):
    db = get_db()

    row = db.execute(
        "SELECT COUNT(*) FROM recipes WHERE owner_id = ?",
        (user_id,),
    ).fetchone()
    return row[0]

