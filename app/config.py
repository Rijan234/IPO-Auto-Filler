import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

BASE_URL = "https://meroshare.cdsc.com.np"
SESSION_HOLD_SECONDS = 5 * 60


@dataclass(frozen=True)
class URLs:
    login: str = f"{BASE_URL}/#/login"
    dashboard: str = f"{BASE_URL}/#/dashboard"
    asba: str = f"{BASE_URL}/#/asba"


@dataclass(frozen=True)
class Settings:
    username: str
    password: str
    dp_id: str
    crn: str
    transaction_pin: str


def require_env(key: str) -> str:
    value = os.getenv(key)
    if not value:
        raise SystemExit(f"Missing {key} in .env")
    return value


def load_settings() -> Settings:
    dp_id = (os.getenv("DP_NAME") or require_env("DP_ID")).strip()
    return Settings(
        username=require_env("MEROSHARE_USERNAME"),
        password=require_env("MEROSHARE_PASSWORD"),
        dp_id=dp_id,
        crn=require_env("CRN_NUMBER"),
        transaction_pin=require_env("TRANSACTION_PIN"),
    )
