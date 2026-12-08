"""Example 2: Audit a Hyperliquid or Polymarket 0x wallet & simulate copy-trading (Free, zero key).

Pass a public 0x wallet address as argv[1], or omit it to sample a live active trader from public tape.

Docs: https://feraterra.app/docs#workflow-audit
"""

from __future__ import annotations

import subprocess
import sys


def main() -> int:
    target = [sys.argv[1]] if len(sys.argv) > 1 else ["--sample", "--venue", "hyperliquid"]

    print("=== 1) 0x Wallet Execution Bleed Audit ===")
    subprocess.run([sys.executable, "-m", "arenatwin.cli", "audit", *target], check=True)

    print("\n=== 2) 0x Whale Copy-Trade Feasibility Simulator ($500 clip, 2000ms lag) ===")
    subprocess.run(
        [
            sys.executable,
            "-m",
            "arenatwin.cli",
            "copy-sim",
            *target,
            "--clip-usd",
            "500",
            "--delay-ms",
            "2000",
        ],
        check=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
