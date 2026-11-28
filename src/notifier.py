import logging
from telethon import TelegramClient

logger = logging.getLogger(__name__)


async def send_deal_alert(client: TelegramClient, chat_id: int, deal: dict, group_name: str):
    lines = [
        f"DEAL: {deal['product']}",
        f"Group: {group_name}",
        f"Match: {deal['score']:.0f}%",
    ]
    if deal.get("price"):
        lines.append(f"Price: {deal['price']}")
    if deal.get("url"):
        lines.append(deal["url"])
    try:
        await client.send_message(chat_id, "\n".join(lines))
    except Exception as e:
        logger.error(f"Failed to send alert: {e}")


async def send_coupon_alert(client: TelegramClient, chat_id: int, coupon: dict, group_name: str, watchlist_names: list[str]):
    lines = [
        f"COUPON: {coupon['code']}",
        f"Group: {group_name}",
        f"Category: {', '.join(coupon['categories']) or 'general'}",
        f"May apply to: {', '.join(watchlist_names)}",
        f"Context: {coupon['context'][:120]}",
    ]
    try:
        await client.send_message(chat_id, "\n".join(lines))
    except Exception as e:
        logger.error(f"Failed to send coupon alert: {e}")
