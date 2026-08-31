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
    refresh_secret_key: str =os.getenv("REFRESH_SECRET_KEY","REFRESH_MY_SECRET_KEY")
    jwt_secret_key: str =os.getenv("JWT_SECRET_KEY","JWT_MY_SECRET_KEY")
    algorithm: str =os.getenv("ALGORITHM","HS256")
    access_token_expire_minutes: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES","30"))
    refresh_token_expire_minutes: int = int(os.getenv("REFRESH_TOKEN_EXPIRE_MINUTES","60"))

    # Gmail / SMTP credentials
    mail_username: str = os.getenv("MAIL_USERNAME", "")
    mail_password: str = os.getenv("MAIL_PASSWORD", "")
    mail_from: str = os.getenv("MAIL_FROM", "")
    mail_port: int = int(os.getenv("MAIL_PORT", "587"))
    mail_server: str = os.getenv("MAIL_SERVER", "smtp.gmail.com")
    mail_from_name: str = os.getenv("MAIL_FROM_NAME", "")
    mail_starttls: bool = os.getenv("MAIL_STARTTLS", "True") == "True"
    mail_ssl_tls: bool = os.getenv("MAIL_SSL_BF", "False") == "True"
    use_credentials: bool = os.getenv("USE_CREDENTIALS", "True") == "True"
    validate_certs: bool = os.getenv("VALIDATE_CERTS", "True") == "True"

    @property
    def is_production(self)->bool:
        """This method gives boolean value while it is production environment or not"""
        return self.app_env == "production"

settings= Settings()