#!/usr/bin/env python3
"""
Daily plug-in solar kit / battery price fetcher for plugsolarlab.com/prices/

Reads   data/kits.yaml         (the watchlist you edit)
Writes  data/kit_prices.json   (current price + stats per product)
        data/kit_history.json  (one price point per product per day)

Prices come from each brand's own Shopify store via the public
/products/<handle>.js endpoint. Same approach as the mizumakes filament tracker.

Run locally:   python scripts/kit_prices.py
"""

from __future__ import annotations

import datetime as dt
import json
import os
import pathlib
import statistics
import sys
import time

import requests
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
WATCHLIST = ROOT / "data" / "kits.yaml"
PRICES = ROOT / "data" / "kit_prices.json"
HISTORY = ROOT / "data" / "kit_history.json"

HISTORY_DAYS = 400
DEAL_DROP = 0.10            # 10% under the 90-day median counts as a deal
MIN_PRICE, MAX_PRICE = 50.0, 15000.0
TIMEOUT = 20
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; PlugSolarLabPriceBot/1.0; "
                  "+https://plugsolarlab.com/prices/)",
    "Accept": "application/json",
}


def load_json(path, default):
    if path.exists():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            print(f"WARN: {path.name} is not valid JSON, starting fresh")
    return default


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
                    encoding="utf-8")


def fetch_shopify_product(base, handle):
    url = f"{base.rstrip('/')}/products/{handle}.js"
    for attempt in range(3):
        try:
            r = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
            if r.status_code == 200:
                return r.json()
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(5 * (attempt + 1))
                continue
            raise RuntimeError(f"HTTP {r.status_code} for {url}")
        except requests.RequestException as e:
            if attempt == 2:
                raise RuntimeError(f"{type(e).__name__} for {url}") from e
            time.sleep(5 * (attempt + 1))
    raise RuntimeError(f"gave up on {url}")


def pick_variant(product, match, exclude):
    match = [m.lower() for m in match]
    exclude = [x.lower() for x in exclude]
    hits = []
    for v in product.get("variants", []):
        title = " ".join(filter(None, [v.get("title"), v.get("public_title")])).lower()
        if all(m in title for m in match) and not any(x in title for x in exclude):
            hits.append(v)
    if not hits:
        return None
    in_stock = [v for v in hits if v.get("available")]
    return min(in_stock or hits, key=lambda v: v["price"])


def cents(value):
    if value in (None, "", 0):
        return None
    return round(int(value) / 100.0, 2)


def stats_for(points, today):
    out = {}
    for days in (30, 90):
        cutoff = (today - dt.timedelta(days=days)).isoformat()
        window = [p["p"] for p in points if p["d"] >= cutoff]
        if window:
            out[f"low_{days}"] = min(window)
            out[f"high_{days}"] = max(window)
            out[f"median_{days}"] = round(statistics.median(window), 2)
    out["days_tracked"] = len(points)
    return out


def main():
    cfg = yaml.safe_load(WATCHLIST.read_text(encoding="utf-8"))
    items_cfg = cfg.get("items", [])
    old = load_json(PRICES, {"items": {}})
    history = load_json(HISTORY, {})

    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
    today = now.date()
    today_s = today.isoformat()
    cutoff_s = (today - dt.timedelta(days=HISTORY_DAYS)).isoformat()

    items, ok, failed, skipped = {}, 0, [], 0
    for f in items_cfg:
        fid = f["id"]
        store = f.get("store")
        prev = old.get("items", {}).get(fid, {})
        if not store:
            items[fid] = {"id": fid, "source": "link-only"}
            skipped += 1
            continue

        rec = {"id": fid, "source": "store",
               "store_url": f"{store['base'].rstrip('/')}/products/{store['handle']}"}
        try:
            product = fetch_shopify_product(store["base"], store["handle"])
            v = pick_variant(product, store.get("match", []), store.get("exclude", []))
            if v is None:
                titles = [x.get("title") for x in product.get("variants", [])][:12]
                raise RuntimeError(f"no variant matched {store.get('match')} — saw {titles}")
            price = cents(v["price"])
            compare_at = cents(v.get("compare_at_price"))
            if not (MIN_PRICE <= price <= MAX_PRICE):
                raise RuntimeError(f"price ${price} outside sanity range")
            rec.update({
                "price": price,
                "compare_at": compare_at if compare_at and compare_at > price else None,
                "available": bool(v.get("available")),
                "variant": v.get("title"),
                "checked_at": now.isoformat(),
                "stale": False,
            })
            if f.get("watts"):
                rec["per_w"] = round(price / float(f["watts"]), 2)
            if f.get("wh"):
                rec["per_kwh"] = round(price / (float(f["wh"]) / 1000.0), 0)
            if v.get("id"):
                rec["store_url"] += f"?variant={v['id']}"
            pts = [p for p in history.get(fid, []) if p["d"] != today_s and p["d"] >= cutoff_s]
            pts.append({"d": today_s, "p": price})
            history[fid] = sorted(pts, key=lambda p: p["d"])
            ok += 1
            print(f"OK    {fid:40s} ${price:>8.2f}  {v.get('title')}")
        except Exception as e:
            failed.append(fid)
            print(f"FAIL  {fid:40s} {e}")
            for k in ("price", "compare_at", "available", "variant", "checked_at", "per_w", "per_kwh"):
                if k in prev:
                    rec[k] = prev[k]
            if prev.get("store_url"):
                rec["store_url"] = prev["store_url"]
            rec["stale"] = "price" in rec
            rec["error"] = str(e)[:300]

        rec.update(stats_for(history.get(fid, []), today))
        if rec.get("price") is not None:
            med = rec.get("median_90")
            rec["deal"] = bool(rec.get("compare_at")) or bool(med and rec["price"] <= med * (1 - DEAL_DROP))
            rec["at_low"] = bool(rec.get("low_90") is not None and rec["price"] <= rec["low_90"]
                                 and rec.get("days_tracked", 0) >= 14)
        items[fid] = rec

    live = {f["id"] for f in items_cfg}
    history = {k: v for k, v in history.items() if k in live}
    write_json(PRICES, {"updated": now.isoformat(), "items": items})
    write_json(HISTORY, history)

    summary = f"{ok} updated, {len(failed)} failed, {skipped} link-only"
    print(summary)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as fh:
            fh.write(f"### Kit prices\n{summary}\n")
            for fid in failed:
                fh.write(f"- ❌ `{fid}`: {items[fid].get('error', '')}\n")
    return 1 if ok == 0 and failed else 0


if __name__ == "__main__":
    sys.exit(main())
