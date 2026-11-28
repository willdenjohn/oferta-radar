import asyncio
import logging
import os
from dotenv import load_dotenv
from src.client import create_client
from src.monitor import setup_monitor
from src.db import init_db

load_dotenv()
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")


async def main():
    await init_db()
    client = create_client()
    async with client:
        await client.start(phone=os.environ.get("TG_PHONE"))
        await setup_monitor(client)
        logging.getLogger(__name__).info("Oferta Radar rodando...")
        await client.run_until_disconnected()


if __name__ == "__main__":
    asyncio.run(main())
