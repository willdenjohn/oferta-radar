import logging
from datetime import datetime
from telethon import TelegramClient
from .matcher import match_products
from .watchlist import load_watchlist

logger = logging.getLogger(__name__)


async def scan_groups(client: TelegramClient, query: str | None = None, limit: int = 500) -> list[dict]:
    watchlist = load_watchlist()
    group_ids = watchlist.get("groups") or []
    products = list(watchlist["products"])

    if query:
        products.append({"name": query, "keywords": [query], "categories": []})

    if not group_ids:
        logger.info("No groups configured — discovering from dialogs")
        async for dialog in client.iter_dialogs():
            if dialog.is_group or dialog.is_channel:
                group_ids.append(dialog.id)
        logger.info(f"Found {len(group_ids)} groups/channels")

    results = []
    for gid in group_ids:
        try:
            group = await client.get_entity(gid)
            group_name = getattr(group, "title", str(gid))
            count = 0
            async for msg in client.iter_messages(gid, limit=limit):
                if not msg.text:
                    continue
                for match in match_products(msg.text, products):
                    results.append({
                        "group": group_name,
                        "date": msg.date,
                        "product": match["product"],
                        "score": match["score"],
                        "price": match.get("price"),
                        "url": match.get("url"),
                        "text": msg.text[:300],
                    })
                count += 1
            logger.info(f"Scanned {count} messages in {group_name}")
        except Exception as e:
            logger.error(f"Error scanning group {gid}: {e}")

    results.sort(key=lambda x: (x["score"], x["date"]), reverse=True)
    return results


def print_results(results: list[dict]):
    if not results:
        print("No matches found.")
        return
    print(f"\n{len(results)} match(es) found:\n")
    for r in results:
        date_str = r["date"].strftime("%Y-%m-%d %H:%M") if isinstance(r["date"], datetime) else str(r["date"])
        print(f"[{r['score']:.0f}%] {r['product']} — {r['group']} — {date_str}")
        if r.get("price"):
            print(f"  Price: {r['price']}")
        if r.get("url"):
            print(f"  URL: {r['url']}")
        print(f"  {r['text'][:120]}")
        print()
