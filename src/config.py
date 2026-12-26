import os
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent

load_dotenv(PROJECT_ROOT / ".env")


def get_required_env(name: str) -> str:
    value = os.getenv(name)

    if not value or not value.strip():
        raise ValueError(f"Missing environment variable: {name}")

    return value.strip()


API_URL = "https://api.hardcover.app/v1/graphql"

API_TOKEN = get_required_env("HARDCOVER_TOKEN")

USER_ID = int(get_required_env("HARDCOVER_USER_ID"))

TECH_LIST_ID = int(get_required_env("HARDCOVER_LIST_ID"))