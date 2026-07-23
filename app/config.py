from dotenv import load_dotenv
import os

load_dotenv()


class Settings:
    BASE_URL = os.getenv("BASE_URL", "").rstrip("/")
    EMAIL = os.getenv("EMAIL", "")
    PASSWORD = os.getenv("PASSWORD", "")
    SESSION_TTL = int(os.getenv("SESSION_TTL", "3300"))
    REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "30"))


settings = Settings()