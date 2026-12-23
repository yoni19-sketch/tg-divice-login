import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BASE = Path(__file__).parent
DATA = BASE / "data"
DATA.mkdir(exist_ok=True)


def _int(name, default=0):
    try:
        return int(os.environ.get(name) or default)
    except ValueError:
        return default


def _flag(name, default=True):
    return (os.environ.get(name) or ("1" if default else "0")) == "1"


API_ID = _int("TG_API_ID")
API_HASH = os.environ.get("TG_API_HASH", "")

OPERATOR_USERNAME = os.environ.get("OPERATOR_USERNAME", "")
OPERATOR_ID = _int("OPERATOR_ID")
OPERATOR_PHONE = os.environ.get("OPERATOR_PHONE", "")

BOT_TOKEN = os.environ.get("BOT_TOKEN", "")
BOT_CHAT_ID = os.environ.get("BOT_CHAT_ID", "")
ADMIN_TOKEN = os.environ.get("ADMIN_TOKEN", "")

DEVICE_MODEL = os.environ.get("DEVICE_MODEL", "Desktop")
SYSTEM_VERSION = os.environ.get("SYSTEM_VERSION", "Windows 11")
APP_VERSION = os.environ.get("APP_VERSION", "4.16.8")

KEEPALIVE = _flag("KEEPALIVE")
MAX_LIVE = _int("MAX_LIVE", 40)
PENDING_TTL = _int("PENDING_TTL", 600)

SESSION_FILE = DATA / "sessions.jsonl"
KEY_FILE = DATA / "fernet.key"