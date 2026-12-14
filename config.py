import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # shared defaults go here
    DATABASE = os.getenv("RECIPES_DB_PATH", "recipes.db")
    JWT_SECRET = os.getenv("JWT_SECRET")
    DEBUG = os.getenv("DEBUG", "false") .lower() == "true"

    def __init__(self):
        if not self.JWT_SECRET:
            raise RuntimeError("JWT_SECRET enviornment variable is required but not set")
        
    


class DevelopmentConfig(Config):
    # dev-only overrides
    #DATABASE = "recipes-dev.db"
    pass
    


class TestingConfig(Config):
    # test-only overrides
    DATABASE = "testing_recipes.db"
    


class ProductionConfig(Config):
    # prod-only overrides

    pass