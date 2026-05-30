"""
TradingView → Telegram Alert Bot
Receives webhook from TradingView, forwards formatted message to Telegram.
Deploy on Railway (free) — runs 24/7.
"""

import os
import json
import urllib.request
from flask import Flask, request, jsonify
from datetime import datetime
import pytz

app = Flask(__name__)

TELEGRAM_BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
TELEGRAM_CHAT_ID   = os.environ["TELEGRAM_CHAT_ID"]


# ── Helpers ──────────────────────────────────────────────────────────────────

def ist_now() -> str:
    return datetime.now(pytz.timezone("Asia/Kolkata")).strftime("%d %b %Y, %H:%M:%S IST")


def send_telegram(text: str):
    payload = json.dumps({
        "chat_id":    TELEGRAM_CHAT_ID,
        "text":       text,
        "parse_mode": "HTML",
        "disable_web_page_preview": True,
    }).encode()
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    req = urllib.request.Request(url, data=payload,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read())


def format_message(data: dict) -> str:
    """
    TradingView sends whatever text you put in the alert message field.
    We expect JSON like:
    {
      "ticker":    "RELIANCE",
      "price":     "2945.30",
      "action":    "BUY",          // BUY | SELL | ALERT
      "condition": "Price crossed above 2900",
      "interval":  "1h"
    }
    Falls back to raw text if not JSON.
    """
    ticker    = data.get("ticker",    "UNKNOWN")
    price     = data.get("price",     "N/A")
    action    = data.get("action",    "ALERT").upper()
    condition = data.get("condition", "Alert triggered")
    interval  = data.get("interval",  "")

    action_icons = {"BUY": "🟢", "SELL": "🔴", "ALERT": "🟡"}
    icon = action_icons.get(action, "🔔")

    interval_str = f"  ·  <code>{interval}</code>" if interval else ""

    return (
        f"{icon} <b>{action}: {ticker}</b>{interval_str}\n"
        f"🕐 {ist_now()}\n\n"
        f"💰 Price: <code>₹{price}</code>\n"
        f"📋 {condition}\n\n"
        f"<i>via TradingView</i>"
    )


# ── Routes ────────────────────────────────────────────────────────────────────

@app.route("/", methods=["GET"])
def health():
    return jsonify({"status": "ok", "message": "TradingView→Telegram bot is running ✅"})


@app.route("/webhook", methods=["POST"])
def webhook():
    """TradingView posts alert payload here."""
    try:
        # Try to parse as JSON
        try:
            raw  = request.get_data(as_text=True)
            data = json.loads(raw)
        except Exception:
            # Plain text fallback — wrap it
            data = {"condition": request.get_data(as_text=True) or "Alert triggered"}

        msg    = format_message(data)
        result = send_telegram(msg)

        if result.get("ok"):
            print(f"[{ist_now()}] ✅ Alert sent: {data.get('ticker','?')} {data.get('action','')}")
            return jsonify({"status": "sent"}), 200
        else:
            print(f"[{ist_now()}] ❌ Telegram error: {result}")
            return jsonify({"status": "telegram_error", "detail": result}), 500

    except Exception as e:
        print(f"[{ist_now()}] ❌ Exception: {e}")
        return jsonify({"status": "error", "detail": str(e)}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
