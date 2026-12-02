import os

DB = os.getenv("DATABASE_URL", "sqlite:///data.db")
KEY = os.getenv("MY_FAKE_KEY", "")
