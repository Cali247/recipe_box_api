from app import create_app

app = create_app("testing")

with app.test_client() as client:
    response = client.get("/")
    print("Status:", response.status_code)
    print("JSON:", response.get_json())

    register_response = client.post(
        "/register",
        json={"email": "testuser@example.com", "password": "testpassword"},
    )
    print("Register status:", register_response.status_code)
    print("Register JSON:", register_response.get_json())

    login_response = client.post(
        "/login",
        json={"email": "testuser@example.com", "password": "testpassword"},
    )
    print("Login status:", login_response.status_code)
    print("Login JSON:", login_response.get_json())
    
print("Testing app created with DB:", app.config["DATABASE"])