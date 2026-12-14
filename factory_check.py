from app import create_app

app1 = create_app("development")
app2 = create_app("development")

print("app1 id:", id(app1))
print("app2 id:", id(app2))
print("same object?", app1 is app2)

from app import create_app

dev_app = create_app("development")
prod_app = create_app("production")

print("DEV DATABASE:", dev_app.config["DATABASE"])
print("PROD DATABASE:", prod_app.config["DATABASE"])