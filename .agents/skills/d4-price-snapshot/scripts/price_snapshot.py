"""Keyless snapshot of public OpenRouter prices. Stdlib only. Never sends credentials."""
import argparse
import csv
import datetime as dt
import json
import os
import sys
import urllib.error
import urllib.request

BASE = "https://openrouter.ai/api/v1"


def get(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": "d4-price-snapshot"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def per_m(v) -> str:
    try:
        return f"{float(v) * 1e6:.4f}"
    except (TypeError, ValueError):
        return ""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("ids", nargs="+")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    stamp = dt.datetime.now(dt.timezone.utc).isoformat()
    data = {m["id"]: m for m in get(f"{BASE}/models")["data"]}
    found = {i: data.get(i) for i in a.ids}

    endpoints = {}
    for i in a.ids:
        base_id = i.split(":")[0]
        try:
            endpoints[i] = get(f"{BASE}/models/{base_id}/endpoints")
        except urllib.error.HTTPError as e:
            endpoints[i] = "NOT AVAILABLE WITHOUT KEY" if e.code in (401, 403) else f"HTTP {e.code}"
        except Exception as e:  # network or parse error: record it, do not retry with auth
            endpoints[i] = f"ERROR {type(e).__name__}"

    with open(os.path.join(a.out, "prices_snapshot.json"), "w", encoding="utf-8") as f:
        json.dump({"fetched_utc": stamp, "models": found, "endpoints": endpoints}, f, indent=2)
    with open(os.path.join(a.out, "prices_table.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "found", "usd_per_M_in", "usd_per_M_out", "usd_per_M_cache_read",
                    "request", "context_length", "supports_reasoning", "fetched_utc"])
        for i, m in found.items():
            if not m:
                w.writerow([i, "NO", "", "", "", "", "", "", stamp])
                continue
            p = m.get("pricing", {})
            w.writerow([i, "YES", per_m(p.get("prompt")), per_m(p.get("completion")),
                        per_m(p.get("input_cache_read")), p.get("request", ""),
                        m.get("context_length", ""),
                        "reasoning" in (m.get("supported_parameters") or []), stamp])
    print(f"wrote {a.out}; missing ids: {[i for i, m in found.items() if not m]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
