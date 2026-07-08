import os
import yaml
from dotenv import load_dotenv

load_dotenv()


class Config:
    BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
    CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
    DATABASE = os.getenv("DATABASE", "ps5sentinel.db")
    CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", "120"))
    HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"

    with open("config.yaml", "r") as f:
        CONFIG = yaml.safe_load(f)

    STORES = CONFIG["stores"]
    PINCODES = CONFIG["pincodes"]
    MODELS = CONFIG["models"]