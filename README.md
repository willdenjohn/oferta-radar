# oferta-radar

Telegram group deal monitor with fuzzy product matching and smart coupon cross-matching.

Monitors your deal groups in real-time and notifies you when a product you are watching appears — even when Telegram's own search misses it. Also scans message history on demand.

## Features

- Real-time monitoring of Telegram groups
- Fuzzy matching — catches typos and abbreviations (`motog85`, `moto g 85`, `g85`)
- Coupon cross-matching — detects coupons that may apply to your watchlist products even when posted for another item
- Historical scanner — search past messages that Telegram's search engine misses
- SQLite persistence — avoids duplicate notifications
- Notifications sent directly to your Telegram account

## Requirements

- Python 3.11+
- Telegram API credentials from [my.telegram.org](https://my.telegram.org/apps)

## Setup

```bash
git clone https://github.com/willdenjohn/oferta-radar.git
cd oferta-radar
pip install -r requirements.txt
cp .env.example .env
```

Fill in `.env`:

```env
TG_API_ID=12345678
TG_API_HASH=your_hash_here
TG_PHONE=+5511999999999
TG_NOTIFY_CHAT_ID=your_telegram_user_id
```

Get your `TG_NOTIFY_CHAT_ID` from [@userinfobot](https://t.me/userinfobot).

## Configuration

Edit `config/watchlist.yaml`:

```yaml
products:
  - name: "Moto G85"
    keywords: ["moto g85", "motog85", "g85", "g 85"]
    categories: ["smartphone"]

groups:
  - -1001234567890   # group/channel ID (negative for supergroups)
```

Leave `groups: []` to monitor all groups and channels you are in.

Product `categories` must match keys defined in `src/coupon.py`:
`smartphone`, `electronics`, `computer`, `audio`, `wearable`

## Usage

**Start real-time monitor:**
```bash
python main.py
# or explicitly:
python main.py monitor
```

**Search message history:**
```bash
python main.py scan
python main.py scan "Moto G85"
python main.py scan "Samsung A55"
```

The scanner reads up to 500 recent messages per group by default and applies the same fuzzy matching as the monitor.

On first run, Telegram will ask for your phone number and an SMS code to authenticate. The session is saved locally (`oferta_radar.session`) and reused on subsequent runs.

## Project structure

```
oferta-radar/
├── src/
│   ├── client.py      # Telegram client setup
│   ├── monitor.py     # Real-time message handler
│   ├── scanner.py     # Historical search
│   ├── matcher.py     # Fuzzy product matching
│   ├── coupon.py      # Coupon extraction and cross-matching
│   ├── notifier.py    # Telegram notification sender
│   ├── watchlist.py   # Watchlist loader
│   └── db.py          # SQLite persistence
├── config/
│   └── watchlist.yaml
├── data/              # Created at runtime (gitignored)
├── main.py
├── requirements.txt
└── .env.example
```

## Roadmap

- WhatsApp notifications via Z-API
- Price comparison across marketplaces (Mercado Livre, Amazon)
- Price ceiling filter per product
- Web dashboard for browsing saved deals
