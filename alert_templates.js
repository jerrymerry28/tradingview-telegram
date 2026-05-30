// ─────────────────────────────────────────────────────────────────────────────
// TradingView Alert Message Templates
// Copy-paste these into TradingView's "Message" field when creating an alert.
// The {{...}} placeholders are auto-filled by TradingView.
// ─────────────────────────────────────────────────────────────────────────────


// ── 1. Price Cross Alert (most common) ───────────────────────────────────────
{
  "ticker":    "{{ticker}}",
  "price":     "{{close}}",
  "action":    "ALERT",
  "condition": "Price crossed {{plot_0}} on {{interval}} chart",
  "interval":  "{{interval}}"
}


// ── 2. Buy Signal ─────────────────────────────────────────────────────────────
{
  "ticker":    "{{ticker}}",
  "price":     "{{close}}",
  "action":    "BUY",
  "condition": "RSI oversold — potential reversal on {{interval}}",
  "interval":  "{{interval}}"
}


// ── 3. Sell Signal ────────────────────────────────────────────────────────────
{
  "ticker":    "{{ticker}}",
  "price":     "{{close}}",
  "action":    "SELL",
  "condition": "Price broke below support — bearish signal on {{interval}}",
  "interval":  "{{interval}}"
}


// ── 4. Volume Spike ───────────────────────────────────────────────────────────
{
  "ticker":    "{{ticker}}",
  "price":     "{{close}}",
  "action":    "ALERT",
  "condition": "Volume spike detected — {{volume}} units on {{interval}}",
  "interval":  "{{interval}}"
}


// ── 5. SEBI / News Alert (manual) ─────────────────────────────────────────────
{
  "ticker":    "RELIANCE",
  "price":     "{{close}}",
  "action":    "ALERT",
  "condition": "SEBI notice filed — check news feed",
  "interval":  "1D"
}


// ─────────────────────────────────────────────────────────────────────────────
// AVAILABLE TradingView PLACEHOLDERS:
//   {{ticker}}    — symbol name e.g. NSE:RELIANCE
//   {{close}}     — last close price
//   {{volume}}    — current bar volume
//   {{interval}}  — chart timeframe e.g. 1h, 1D
//   {{time}}      — bar time
//   {{plot_0}}    — value of first plot in your indicator
//   {{strategy.order.action}}   — for strategy alerts: buy/sell
//   {{strategy.order.price}}    — strategy order price
// ─────────────────────────────────────────────────────────────────────────────
