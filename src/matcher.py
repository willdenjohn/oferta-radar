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


def _score_keyword(keyword: str, text_lower: str) -> int:
    kw = keyword.lower()

    if re.search(r"\b" + re.escape(kw) + r"\b", text_lower):
        return 100

    tokens = kw.split()
    if len(tokens) > 1:
        if all(re.search(r"\b" + re.escape(t) + r"\b", text_lower) for t in tokens if len(t) >= 2):
            return 90
        return 0

    if len(kw) <= 5:
        return 100 if kw in text_lower else 0

    return fuzz.partial_ratio(kw, text_lower)


def _strip_urls(text: str) -> str:
    return re.sub(r"https?://\S+", " ", text)


def match_products(text: str, watchlist: list[dict], threshold: int = 80) -> list[dict]:
    text_lower = _strip_urls(text).lower()
    matches = []
    for product in watchlist:
        for keyword in product["keywords"]:
            score = _score_keyword(keyword, text_lower)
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
