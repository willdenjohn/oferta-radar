import asyncio
import logging
import os
import sys
from dotenv import load_dotenv
from src.client import create_client
from src.monitor import setup_monitor
from src.scanner import scan_groups, print_results
from src.db import init_db

load_dotenv()
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

logger = logging.getLogger(__name__)


async def monitor_main():
    await init_db()
    client = create_client()
    async with client:
        await client.start(phone=os.environ.get("TG_PHONE"))
        await setup_monitor(client)
        logger.info("Oferta Radar running...")
        await client.run_until_disconnected()


async def scan_main(query: str | None):
    client = create_client()
    async with client:
        await client.start(phone=os.environ.get("TG_PHONE"))
        results = await scan_groups(client, query=query)
        print_results(results)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "monitor"
    if mode == "monitor":
        asyncio.run(monitor_main())
    elif mode == "scan":
        query = sys.argv[2] if len(sys.argv) > 2 else None
        asyncio.run(scan_main(query))
    else:
        print(f"Unknown command: {mode}\nUsage: python main.py [monitor|scan [query]]")
        sys.exit(1)
