# TradingView → Telegram Alert Bot

Real-time stock alerts sent to your Telegram channel the **moment** TradingView fires —
even when your computer is completely off.

```
TradingView alert fires
        ↓  (webhook, instant)
  Railway server (24/7 free)
        ↓  (Telegram API)
  Your Telegram Channel ✅
```

---

## 📁 Files

```
tradingview-telegram/
├── main.py               ← Flask webhook server
├── requirements.txt      ← Python dependencies
├── Procfile              ← Railway start command
├── alert_templates.js    ← Copy-paste alert messages for TradingView
└── README.md
```

---

## 🚀 Setup — 4 Steps

---

### STEP 1 — Create your Telegram Bot (2 min)

1. Open Telegram → search **@BotFather**
2. Send `/newbot` → give it a name → copy the **Bot Token**
3. Add the bot as **Admin** to your channel
4. Get your channel's Chat ID:
   - Public channel: just use `@yourchannel`
   - Private channel: forward a message to `@userinfobot` or visit:
     `https://api.telegram.org/bot<TOKEN>/getUpdates` after sending a message

---

### STEP 2 — Deploy to Railway (free, 5 min)

Railway gives you a **free always-on server** — no credit card needed for hobby plan.

1. Go to **https://railway.app** → sign up with GitHub
2. Click **"New Project"** → **"Deploy from GitHub repo"**
3. Push this folder to a GitHub repo first, then select it
   ```bash
   git init
   git add .
   git commit -m "init"
   git remote add origin https://github.com/YOUR_USERNAME/tv-telegram-bot.git
   git push -u origin main
   ```
4. In Railway dashboard → your project → **Variables** tab → add:

   | Key                   | Value                        |
   |-----------------------|------------------------------|
   | `TELEGRAM_BOT_TOKEN`  | your token from BotFather    |
   | `TELEGRAM_CHAT_ID`    | `@yourchannel` or `-100xxx`  |

5. Railway auto-deploys. You'll get a URL like:
   `https://tv-telegram-bot-production.up.railway.app`

6. Test it — visit your URL in a browser, you should see:
   ```json
   {"status": "ok", "message": "TradingView→Telegram bot is running ✅"}
   ```

Your **webhook URL** is: `https://YOUR-RAILWAY-URL/webhook`

---

### STEP 3 — Create Alert on TradingView (2 min)

1. Open **TradingView** → open any NSE chart (e.g. NSE:RELIANCE)
2. Click the **alarm clock icon** (top toolbar) → **"Create Alert"**
3. Set your condition (price crosses, RSI level, volume spike, etc.)
4. In the **"Notifications"** tab:
   - ✅ Check **"Webhook URL"**
   - Paste: `https://YOUR-RAILWAY-URL/webhook`
5. In the **"Message"** field — paste one of these templates (from `alert_templates.js`):

```json
{
  "ticker":    "{{ticker}}",
  "price":     "{{close}}",
  "action":    "ALERT",
  "condition": "Price crossed level on {{interval}} chart",
  "interval":  "{{interval}}"
}
```

6. Click **"Create"** ✅

> ⚠️ **TradingView free plan** allows **1 active alert** at a time.
> **TradingView Pro** ($15/mo) gives unlimited alerts + faster webhook delivery.
> You can still test everything with the free 1-alert limit.

---

### STEP 4 — Test it

Trigger your alert manually in TradingView (or wait for it to fire naturally).

You'll receive a Telegram message like:

```
🟡 ALERT: NSE:RELIANCE  ·  1h
🕐 30 May 2026, 14:32:11 IST

💰 Price: ₹2,945.30
📋 Price crossed 2900 on 1h chart

via TradingView
```

---

## 🔧 Customising the Message Format

Edit `main.py` → `format_message()` function to change how alerts look.

To add more fields (e.g. RSI value, MACD signal), add them to your TradingView
JSON template using `{{plot_0}}`, `{{plot_1}}` etc., then read them in `format_message()`.

---

## 💡 Alert Ideas for NSE Stocks

| Alert Type              | TradingView Condition                  |
|-------------------------|----------------------------------------|
| Price breakout          | Close crosses above resistance level   |
| Stop loss hit           | Close crosses below support level      |
| RSI overbought          | RSI(14) crosses above 70               |
| RSI oversold            | RSI(14) crosses below 30               |
| Volume spike            | Volume > 2× 20-day average             |
| Moving average cross    | EMA(9) crosses EMA(21)                 |
| Nifty crash             | NIFTY50 drops more than 1% in 1 bar   |

---

## 🆓 Free Tier Limits

| Service       | Free Limit                              |
|---------------|-----------------------------------------|
| Railway       | $5 credit/month (plenty for this bot)   |
| TradingView   | 1 active alert, 1 webhook               |
| Telegram API  | Unlimited messages                      |
