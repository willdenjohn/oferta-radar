import logging
from telethon import TelegramClient

logger = logging.getLogger(__name__)


async def send_deal_alert(client: TelegramClient, chat_id: int, deal: dict, group_name: str):
    lines = [
        f"OFERTA: {deal['product']}",
        f"Grupo: {group_name}",
        f"Match: {deal['score']:.0f}%",
    ]
    if deal.get("price"):
        lines.append(f"Preco: {deal['price']}")
    if deal.get("url"):
        lines.append(deal["url"])
    try:
        await client.send_message(chat_id, "\n".join(lines))
    except Exception as e:
        logger.error(f"Erro ao notificar: {e}")


async def send_coupon_alert(client: TelegramClient, chat_id: int, coupon: dict, group_name: str, watchlist_names: list[str]):
    lines = [
        f"CUPOM: {coupon['code']}",
        f"Grupo: {group_name}",
        f"Categoria: {', '.join(coupon['categories']) or 'geral'}",
        f"Pode servir para: {', '.join(watchlist_names)}",
        f"Contexto: {coupon['context'][:120]}",
    ]
    try:
        await client.send_message(chat_id, "\n".join(lines))
    except Exception as e:
        logger.error(f"Erro ao notificar cupom: {e}")
