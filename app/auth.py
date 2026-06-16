from authx import AuthX, AuthXConfig
from datetime import timedelta
from pathlib import Path
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")

config = AuthXConfig(
  JWT_SECRET_KEY = JWT_SECRET_KEY,
  JWT_TOKEN_LOCATION=["headers"],
  JWT_ACCESS_TOKEN_EXPIRES=timedelta(days=30)
)
# config.JWT_ACCESS_CSRF_COOKIE_NAME = "my_token"

auth = AuthX(config=config)
