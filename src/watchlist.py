import yaml
from pathlib import Path

DEFAULT_WATCHLIST = {"products": [], "groups": []}


def load_watchlist() -> dict:
    path = Path("config/watchlist.yaml")
    if not path.exists():
        return DEFAULT_WATCHLIST
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)
