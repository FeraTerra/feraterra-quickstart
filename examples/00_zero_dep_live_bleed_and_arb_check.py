#!/usr/bin/env python3
"""Zero-dependency live Hyperliquid & Polymarket L2 book-walk + 0x wallet bleed diagnostic.

Runs with Python 3 standard library only (zero pip packages or API keys required):

    python examples/00_zero_dep_live_bleed_and_arb_check.py
    python examples/00_zero_dep_live_bleed_and_arb_check.py 0xYourPublicWallet --venue auto --clip-usd 5000

Docs & C++23 local Shadow-CLOB manual: https://feraterra.app/docs
"""

from __future__ import annotations

import argparse
import json
import urllib.parse
import urllib.request
from typing import Any

API_ORIGIN = "https://feraterra.app"
MCP_URL = "https://mcp.feraterra.app/mcp"


def _http_json(url: str, payload: dict[str, Any] | None = None, timeout: float = 25.0) -> dict[str, Any]:
    headers = {
        "Accept": "application/json",
        "User-Agent": "feraterra-quickstart-zero-dep/1.3.3",
    }
    data = None
    method = "GET"
    if payload is not None:
        method = "POST"
        headers["Content-Type"] = "application/json"
        data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Zero-dependency live Hyperliquid/Polymarket L2 book-walk & 0x wallet execution audit."
    )
    ap.add_argument(
        "wallet",
        nargs="?",
        default="sample",
        help="Public 42-char 0x Hyperliquid or Polymarket wallet address (default: 'sample' live active trader).",
    )
    ap.add_argument("--venue", choices=["auto", "hyperliquid", "polymarket"], default="auto")
    ap.add_argument("--clip-usd", type=float, default=5000.0, help="Target USD clip size for L2 book-walk scan.")
    args = ap.parse_args(argv)

    clip = max(50.0, min(250_000.0, float(args.clip_usd)))
    print(f"=== 1) Live L2 Order-Book Funding Carry & Complement Scan (${clip:,.0f} clip) ===")
    qs = urllib.parse.urlencode({"venue": "all", "direction": "positive", "clip_usd": int(round(clip)), "top": 3})
    scan = _http_json(f"{API_ORIGIN}/api/scan?{qs}")
    hl_markets = (scan.get("hyperliquid") or {}).get("markets") or []
    pm_markets = (scan.get("polymarket") or {}).get("markets") or []
    for row in hl_markets[:3]:
        sym = row.get("symbol") or row.get("coin") or "PERP"
        apr = row.get("annualized_apr_pct") or row.get("funding_apr_pct") or row.get("apr_pct") or 0.0
        slip = row.get("book_walk_slippage_bps") or row.get("slippage_bps") or 0.0
        print(f"  [hyperliquid] {sym:<12} | funding APR: {float(apr):+7.2f}% | L2 book-walk drag: {float(slip):.2f} bps")
    for row in pm_markets[:3]:
        slug = str(row.get("slug") or row.get("question") or "polymarket")[:44]
        edge = row.get("net_arb_bps") or row.get("arb_edge_bps") or row.get("edge_bps") or 0.0
        print(f"  [polymarket]  {slug:<44} | net complement edge: {float(edge):+6.2f} bps")
    print(f"  Full interactive scanner: {API_ORIGIN}/tools/live-market-scanner\n")

    eff_venue = "hyperliquid" if (args.wallet == "sample" and args.venue == "auto") else args.venue
    print(f"=== 2) Public 0x Wallet Execution Bleed Audit (target={args.wallet}, venue={eff_venue}) ===")
    rpc = _http_json(
        MCP_URL,
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "tools/call",
            "params": {
                "name": "feraterra_audit_wallet",
                "arguments": {"wallet": args.wallet, "venue": eff_venue, "max_fills": 250},
            },
        },
    )
    aud = json.loads(rpc["result"]["content"][0]["text"])
    wallet_addr = str(aud.get("wallet") or args.wallet)
    venue_used = str(aud.get("venue") or eff_venue)
    fills = int(aud.get("fills_analyzed") or 0)
    fees = float(aud.get("total_fees_usd") or 0.0)
    toxic = abs(float(aud.get("toxic_maker_loss_1m_usd") or 0.0))
    by_coin = aud.get("by_coin") or []
    top_coin = by_coin[0].get("coin", "N/A") if (isinstance(by_coin, list) and by_coin) else "N/A"
    be_bps = (
        float(by_coin[0].get("breakeven_extra_spread_bps") or 0.0)
        if (isinstance(by_coin, list) and by_coin)
        else 0.0
    )
    print(f"  Audited Wallet         : {wallet_addr} ({venue_used}, {fills} recent fills)")
    print(f"  Exchange Fee Drag      : ${fees:,.2f}")
    print(f"  60s Stale-Quote Bleed  : ${toxic:,.2f} (top bleeding market: {top_coin})")
    print(f"  Breakeven Extra Spread : +{be_bps:.2f} bps half-spread widening")
    print(f"  Interactive Tearsheet  : {API_ORIGIN}/audit?wallet={wallet_addr}&venue={venue_used}")
    print(f"  Local C++23 Auto-Tuner : pip install -U feraterra && feraterra tune {wallet_addr} --venue {venue_used}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
