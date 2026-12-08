"""Example 3: Launch local `feraterra up` Shadow-CLOB proxy and query its Polymarket/Hyperliquid REST endpoints.

Demonstrates how unmodified `py-clob-client` (`host="http://127.0.0.1:8085"`) and
`hyperliquid-python-sdk` (`base_url="http://127.0.0.1:8085"`) bots talk directly to
the local C++23 Price-Time FIFO matching engine.

Docs: https://feraterra.app/docs#workflow-proxy
"""

from __future__ import annotations

import json
import subprocess
import sys
import time
import urllib.request


def main() -> int:
    proc = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "arenatwin.cli",
            "up",
            "--venue",
            "polymarket",
            "--pack",
            "polymarket_news_shock",
            "--steps",
            "60",
            "--proxy-port",
            "18085",
            "--ws-port",
            "18086",
            "--dashboard-port",
            "18090",
            "--duration-sec",
            "6",
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    try:
        base = "http://127.0.0.1:18085"
        for _ in range(30):
            try:
                with urllib.request.urlopen(f"{base}/health", timeout=1.0) as resp:
                    if resp.status == 200:
                        break
            except OSError:
                time.sleep(0.2)
        else:
            raise RuntimeError("Shadow-CLOB proxy did not start in time")

        with urllib.request.urlopen(f"{base}/twin/markets", timeout=2.0) as resp:
            markets = json.loads(resp.read().decode("utf-8"))
        print("Active Shadow-CLOB markets:", json.dumps(markets, indent=2)[:500])
    finally:
        proc.terminate()
        proc.wait(timeout=10)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
