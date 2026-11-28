import aiosqlite
from pathlib import Path

DB_PATH = Path("data/oferta_radar.db")


async def init_db():
    DB_PATH.parent.mkdir(exist_ok=True)
    async with aiosqlite.connect(DB_PATH) as db:
        await db.executescript("""
            CREATE TABLE IF NOT EXISTS deals (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                group_id INTEGER,
                group_name TEXT,
                message_id INTEGER,
                text TEXT,
                product_match TEXT,
                score REAL,
                price TEXT,
                url TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(group_id, message_id)
            );
            CREATE TABLE IF NOT EXISTS coupons (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                group_id INTEGER,
                message_id INTEGER,
                code TEXT,
                category TEXT,
                context TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(group_id, message_id, code)
            );
        """)
        await db.commit()


async def save_deal(group_id, group_name, message_id, text, product_match, score, price=None, url=None):
    async with aiosqlite.connect(DB_PATH) as db:
        try:
            cursor = await db.execute(
                "INSERT OR IGNORE INTO deals (group_id, group_name, message_id, text, product_match, score, price, url) VALUES (?,?,?,?,?,?,?,?)",
                (group_id, group_name, message_id, text, product_match, score, price, url),
            )
            await db.commit()
            return cursor.rowcount > 0
        except Exception:
            return False


async def save_coupon(group_id, message_id, code, category, context):
    async with aiosqlite.connect(DB_PATH) as db:
        try:
            await db.execute(
                "INSERT OR IGNORE INTO coupons (group_id, message_id, code, category, context) VALUES (?,?,?,?,?)",
                (group_id, message_id, code, category, context),
            )
            await db.commit()
        except Exception:
            pass
