"""
Application settings loaded from environment variables.

Uses pydantic-settings to read from .env file at the project root.
"""
import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Application configuration."""
    app_env: str = os.getenv("APP_ENV","development")
    mongo_uri: str = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
    db_name: str = os.getenv("DATABASE_NAME","my-easy-cart")
    secret_key: str =os.getenv("SECRET_KEY","")
    algorithm: str =os.getenv("ALGORITHM","")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES","30"))

    @property
    def is_production(self)->bool:
        """This method gives boolean value while it is production environment or not"""
        return self.app_env == "production"

settings= Settings()
