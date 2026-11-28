import os
import logging
from telethon import TelegramClient, events
from .matcher import match_products
from .coupon import extract_coupon_deals
from .notifier import send_deal_alert, send_coupon_alert
from .db import save_deal, save_coupon
from .watchlist import load_watchlist

logger = logging.getLogger(__name__)


async def setup_monitor(client: TelegramClient):
    watchlist = load_watchlist()
    _notify_raw = os.environ.get("TG_NOTIFY_CHAT_ID", "").strip()
    if not _notify_raw:
        logger.error("TG_NOTIFY_CHAT_ID not set — get your ID from @userinfobot on Telegram and add to .env")
        return False
    notify_chat = int(_notify_raw)
    group_ids = watchlist.get("groups") or None

    if not group_ids:
        logger.warning("No groups configured — monitoring all incoming messages")

    product_cats = []
    for p in watchlist["products"]:
        product_cats.extend(p.get("categories", []))
    watchlist_names = [p["name"] for p in watchlist["products"]]

    @client.on(events.NewMessage(chats=group_ids))
    async def handler(event):
        if not event.message.text:
            return

        text = event.message.text
        group_name = getattr(event.chat, "title", str(event.chat_id))

        for match in match_products(text, watchlist["products"]):
            saved = await save_deal(
                event.chat_id, group_name, event.message.id,
                text, match["product"], match["score"],
                match.get("price"), match.get("url"),
            )
            if saved:
                await send_deal_alert(client, notify_chat, match, group_name)

        for coupon in extract_coupon_deals(text):
            await save_coupon(event.chat_id, event.message.id, coupon["code"], str(coupon["categories"]), coupon["context"])
            if coupon["categories"] and any(c in product_cats for c in coupon["categories"]):
                await send_coupon_alert(client, notify_chat, coupon, group_name, watchlist_names)

    logger.info(f"Monitoring | groups: {len(group_ids) if group_ids else 'all'} | products: {len(watchlist['products'])}")
