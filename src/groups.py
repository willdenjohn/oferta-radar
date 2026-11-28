import logging
from telethon import TelegramClient
from telethon.tl.types import Channel, Chat

logger = logging.getLogger(__name__)


async def list_groups(client: TelegramClient):
    print(f"\n{'ID':<20} {'Type':<10} Name")
    print("-" * 60)
    async for dialog in client.iter_dialogs():
        entity = dialog.entity
        if isinstance(entity, (Channel, Chat)):
            kind = "channel" if isinstance(entity, Channel) and entity.broadcast else "group"
            print(f"{dialog.id:<20} {kind:<10} {dialog.name}")
    print("\nCopy the IDs of your deal groups into config/watchlist.yaml under 'groups:'")
