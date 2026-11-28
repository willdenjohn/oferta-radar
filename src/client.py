import os
from telethon import TelegramClient


def create_client() -> TelegramClient:
    api_id = int(os.environ["TG_API_ID"])
    api_hash = os.environ["TG_API_HASH"]
    session = os.environ.get("TG_SESSION", "oferta_radar")
    return TelegramClient(session, api_id, api_hash)
