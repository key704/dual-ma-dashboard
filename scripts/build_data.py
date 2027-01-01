#!/usr/bin/env python3
"""Build data.json for the GitHub Pages mirror from the Cloudflare worker API."""
import json, time, urllib.request

WORKER = "https://dual-ma-dashboard.ting520.workers.dev"
SYMBOLS = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "XAUTUSDT", "XNVDAUSDT",
           "ANTUSDT", "XTSLAUSDT", "XSPCXUSDT", "HYPEUSDT"]
INTERVALS = ["5m", "15m", "1h", "4h", "1d"]

def get(url):
    import subprocess
    r = subprocess.run(["curl", "-s", "-m", "30", url], capture_output=True, text=True)
    return json.loads(r.stdout)

def main():
    data = {}
    for s in SYMBOLS:
        for i in INTERVALS:
            try:
                data[f"{s}_{i}"] = get(f"{WORKER}/api/data?symbol={s}&interval={i}")
            except Exception as e:
                print("fail", s, i, e)
    try:
        signals = get(f"{WORKER}/api/signals")
    except Exception:
        signals = {"signals": []}
    bundle = {"updated": int(time.time() * 1000), "data": data, "signals": signals}
    with open("data.json", "w") as f:
        json.dump(bundle, f)
    print("combos", len(data), "signals", len(signals.get("signals", [])))

if __name__ == "__main__":
    main()
