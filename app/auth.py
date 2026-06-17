from authx import AuthX, AuthXConfig
from datetime import timedelta
from app.config import JWT_SECRET_KEY, JWT_ACCESS_TOKEN_EXPIRES_DAYS

config = AuthXConfig(
    JWT_SECRET_KEY=JWT_SECRET_KEY,
    JWT_TOKEN_LOCATION=["headers"],
    JWT_ACCESS_TOKEN_EXPIRES=timedelta(days=JWT_ACCESS_TOKEN_EXPIRES_DAYS)
)

auth = AuthX(config=config)
