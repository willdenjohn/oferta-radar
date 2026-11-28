import re

COUPON_PATTERNS = [
    r"CUPOM[:\s]+([A-Z0-9]{4,20})",
    r"USE[:\s]+([A-Z0-9]{4,20})",
    r"CÓDIGO[:\s]+([A-Z0-9]{4,20})",
    r"CODE[:\s]+([A-Z0-9]{4,20})",
    r"\b([A-Z]{2,}[0-9]{1,3})\b",
]

CATEGORY_KEYWORDS = {
    "smartphone": ["celular", "smartphone", "phone", "iphone", "android", "samsung", "motorola", "xiaomi", "redmi"],
    "eletrônico": ["eletrônico", "eletronico", "tech", "gadget", "eletr"],
    "computador": ["notebook", "laptop", "pc", "computador", "desktop"],
    "áudio": ["fone", "headphone", "earphone", "bluetooth", "speaker", "caixa de som"],
    "wearable": ["smartwatch", "watch", "relógio", "relogio", "band", "pulseira"],
}


def extract_coupons(text: str) -> list[str]:
    coupons = set()
    for pattern in COUPON_PATTERNS:
        for m in re.finditer(pattern, text, re.IGNORECASE):
            code = m.group(1).upper() if m.lastindex else m.group(0).upper()
            if len(code) >= 4:
                coupons.add(code)
    return list(coupons)


def detect_category(text: str) -> list[str]:
    text_lower = text.lower()
    return [cat for cat, keywords in CATEGORY_KEYWORDS.items() if any(kw in text_lower for kw in keywords)]


def extract_coupon_deals(text: str) -> list[dict]:
    coupons = extract_coupons(text)
    if not coupons:
        return []
    categories = detect_category(text)
    return [{"code": c, "categories": categories, "context": text[:200]} for c in coupons]
