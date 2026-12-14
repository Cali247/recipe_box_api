# Acceptance list

1. POST /login with missing email or password
   - Request body: {"username": "admin", "password": "admin-pass-123"} (missing email)
   - Expected: 400 BAD REQUEST, JSON: {"error": "email and password are required"}

2. POST /login with valid user credentials
   - Request body: {"email": "my_user@example.com", "password": "my-user"}
   - Expected: 200 OK, JSON with fields: "email", "id", and a non-empty "token"

3. GET /recipes with a valid token
   - Headers: Authorization: Bearer <valid JWT for an existing user>
   - Expected: 200 OK, JSON array of recipe objects with fields:
     "id", "title", "ingredients", "instructions", "is_public"

4. GET /recipes without a token
   - Headers: none
   - Expected: 200 OK, same JSON array of public recipes as with a valid token


# Target package layout (planned)

recipe-box/
  app.py  # existing entry point
  REFACTOR_PLAN.md
  app/
    __init__.py           # app initialization
    config.py             # configuration settings (DB, secret key, etc.)
    auth.py               # login, JWT, password hashing
    recipes.py            # recipe routes and logic
    db.py                 # database connection and helpers
    errors.py             # error handlers
    middleware.py         # token_required and per-request hooks


# Counts

- Distinct responsibilities in app.py: 6
- Acceptance-list items: 4

# Acceptance List 2:

1. POST /login with missing email or password
- Request body: {"email":"newuser3@example.com","password":""} (missing password)
- Expected: 400, JSON: {"error":"email and password are required"}

2. POST /login with valid user credentials
- Request body: {"email":"newuser3@example.com","password":"password3"}
- Expected: 200,  "email":"newuser3@example.com","id":11,"non-empty token":

3. GET /recipes with a valid token
- Headers: Authorization: Bearer <valid JWT for an existing user>
- Expected: 200 OK, JSON array of recipe objects with fields:
     "id", "title", "ingredients", "instructions", "is_public"
    
4. GET /recipes without a token
- Headers: none
- Expected: 200 OK, same JSON array of public recipes as with a valid token

- Acceptance List items: 4
- Accepted items: 4