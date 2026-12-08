"""Example 1: Run a deterministic 120-step C++23 L3 FIFO vs. Naive Paper benchmark (Free, zero key).

Quantifies the Backtest Illusion Gap ($): queue-blocked non-fills when passive orders sit
behind real depth, plus adverse-selection snipes during in-flight cancellation windows.

Docs: https://feraterra.app/docs#quickstart
"""

from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile


def main() -> int:
    out_dir = pathlib.Path(tempfile.mkdtemp(prefix="feraterra_quickstart_"))
    json_path = out_dir / "report.json"
    html_path = out_dir / "report.html"

    cmd = [
        sys.executable,
        "-m",
        "arenatwin.cli",
        "benchmark",
        "--pack",
        "polymarket_news_shock",
        "--steps",
        "120",
        "--cancel-latency-ms",
        "140",
        "--json-out",
        str(json_path),
        "--html-out",
        str(html_path),
    ]
    print("Running:", " ".join(cmd))
    subprocess.run(cmd, check=True)

    report = json.loads(json_path.read_text(encoding="utf-8"))
    real_pnl = report["real_fifo_net_pnl_usd"]
    naive_pnl = report["naive_paper_net_pnl_usd"]
    gap_usd = report["backtest_illusion_gap_usd"]
    print(f"\nSaved JSON report : {json_path}")
    print(f"Saved HTML5 report: {html_path}")
    print(f"Real C++23 L3 PnL : ${real_pnl:,.2f} | Naive Paper PnL: ${naive_pnl:,.2f} | Illusion Gap: ${gap_usd:,.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
