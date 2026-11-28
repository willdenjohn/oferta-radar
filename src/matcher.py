import re
from rapidfuzz import fuzz


def extract_price(text: str) -> str | None:
    for pattern in [r"R\$\s*[\d\.]+,\d{2}", r"R\$[\d\.]+"]:
        m = re.search(pattern, text, re.IGNORECASE)
        if m:
            return m.group(0)
    return None


def extract_url(text: str) -> str | None:
    m = re.search(r"https?://\S+", text)
    return m.group(0) if m else None


def match_products(text: str, watchlist: list[dict], threshold: int = 65) -> list[dict]:
    text_lower = text.lower()
    matches = []
    for product in watchlist:
        for keyword in product["keywords"]:
            score = fuzz.partial_ratio(keyword.lower(), text_lower)
            if score >= threshold:
                matches.append({
                    "product": product["name"],
                    "keyword": keyword,
                    "score": score,
                    "price": extract_price(text),
                    "url": extract_url(text),
                })
                break
    return sorted(matches, key=lambda x: x["score"], reverse=True)
