import os
from dotenv import load_dotenv

# Load .env
load_dotenv()


class Settings:

    # =========================
    # API KEYS
    # =========================

    API_KEY_1 = os.getenv("API_KEY_1")
    API_KEY_2 = os.getenv("API_KEY_2")

    # =========================
    # DATABASE (Single URL)
    # =========================

    DATABASE_URL = os.getenv(
        "DATABASE_URL",
        "postgresql://postgres:password@localhost:5432/demo"
    )

    # =========================
    # VECTOR DB
    # =========================

    CHROMA_DB_PATH = os.getenv(
        "CHROMA_DB_PATH",
        "./chroma_storage"
    )


settings = Settings()