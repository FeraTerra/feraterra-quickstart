# Fera Terra Quickstart: Polymarket & Hyperliquid L3 Execution Simulator (`v1.3.3`)

Runnable 60-second starter recipes for **[Fera Terra](https://feraterra.app)** (`pip install -U feraterra`), a local C++23 Price-Time FIFO Shadow-CLOB, `0x` wallet execution auditor, whale copy-trade simulator, and `127.0.0.1:8085` wire proxy for **Polymarket** (`py-clob-client`) and **Hyperliquid** (`hyperliquid-python-sdk`).

- **Operational Manual & Full 21-Command CLI Reference:** https://feraterra.app/docs
- **Live Browser `0x` Wallet Auditor & Whale Copy-Trade Simulator:** https://feraterra.app/audit
- **Live Hyperliquid & Polymarket L2 Funding / Arbitrage Scanner:** https://feraterra.app/tools/live-market-scanner

---

## 0. Run Instantly With Zero Package Installs (Python 3 Stdlib Only)

Test live Hyperliquid & Polymarket L2 book-walk slippage and audit any public `0x` wallet in 5 seconds before installing anything:

```bash
python examples/00_zero_dep_live_bleed_and_arb_check.py
python examples/00_zero_dep_live_bleed_and_arb_check.py 0xYourPublicWallet --venue auto --clip-usd 5000
```

---

## 1. Local C++23 Shadow-CLOB CLI in 60 Seconds (Free, Zero API Keys)

```bash
pip install -U feraterra
feraterra doctor

# 1) Walk live Hyperliquid perp & Polymarket CLOB books for funding carry & complement arbs
feraterra scan --venue all --direction positive --clip-usd 5000

# 2) Audit a live Hyperliquid or Polymarket 0x wallet & test whale copy-trade feasibility
feraterra audit --sample --venue hyperliquid
feraterra copy-sim --sample --venue hyperliquid --clip-usd 500 --delay-ms 2000

# 3) Preview C++23 wallet bleed & spread auto-tuning
feraterra tune --sample --venue hyperliquid

# 4) Run a 120-step C++23 L3 FIFO vs. Naive Paper benchmark (writes HTML5 tearsheet)
feraterra benchmark --pack polymarket_news_shock --steps 120 --html-out report.html
```

Or run the included Python scripts directly:

```bash
python examples/00_zero_dep_live_bleed_and_arb_check.py
python examples/01_l3_vs_naive_benchmark.py
python examples/02_audit_and_copy_sim.py
python examples/03_local_shadow_clob_proxy.py
```

---

## 2. Activating `FERATERRA_LICENSE_KEY` (`ft_live_...`)

Free Hobby mode includes `doctor`, `list-packs`, Top-5 `scan`, `import`, `compare`, 250-fill `0x` wallet audits, 50-fill single-delay `copy-sim`, 60s live WebSocket L2 `capture`, and 120-step `polymarket_news_shock` benchmarks.

Unlocking a **[7-Day Pro Pass ($9 one-time, no auto-renewal)](https://feraterra.app/#pricing)** or **Indie / Pro** plan issues an offline Ed25519-signed token (`ft_live_...`) unlocking:
- `feraterra tune`, `feraterra optimize`, and extended `feraterra replay` (full C++23 L3 FIFO spread & cancel-latency sweeps)
- `feraterra copy-sim` 2,000-fill history, 9-point `100ms` to `60s` reaction-delay decay matrix, and full coin allowlists
- `feraterra capture` multi-symbol WebSocket L2 + trade-print recording & 24h `feraterra fetch`
- All 4 crash packs (`flash_crash_5sigma`, `whipsaw_funding_squeeze`, `liquidity_vacuum_cascade`), HTTP 429/502 chaos injection, 16 concurrent markets, and headless GitHub Actions `feraterra ci-gate`

**Linux / macOS (bash / zsh):**
```bash
export FERATERRA_LICENSE_KEY="ft_live_your_signed_token_here"
feraterra doctor
```

**Windows (PowerShell):**
```powershell
$env:FERATERRA_LICENSE_KEY="ft_live_your_signed_token_here"
feraterra doctor
```

---

## 3. Connect Your Unmodified `py-clob-client` or `hyperliquid-python-sdk` Bot

Start `feraterra up` in Terminal 1 (`:8085` REST Shadow-CLOB, `:8086` WebSocket stream, `:8090` live HTML5 dashboard):

```bash
feraterra up --venue hyperliquid --symbols BTC --order-latency-ms 25 --cancel-latency-ms 120
```

Then point your existing SDK at `http://127.0.0.1:8085` in Terminal 2 (zero strategy rewrite required):

```python
# Hyperliquid (hyperliquid-python-sdk)
from hyperliquid.info import Info
from hyperliquid.exchange import Exchange

info = Info(base_url="http://127.0.0.1:8085", skip_ws=True)
exchange = Exchange(wallet, base_url="http://127.0.0.1:8085")

# Polymarket (py-clob-client)
from py_clob_client.client import ClobClient

client = ClobClient(host="http://127.0.0.1:8085", key=TEST_PRIVKEY, chain_id=137)
```

---

## 4. Model Context Protocol (MCP) for Claude Code, Cursor & Windsurf

```bash
# Zero-install remote Streamable HTTP MCP
claude mcp add --transport http feraterra https://mcp.feraterra.app/mcp

# Or local stdio MCP wrapping the embedded C++23 engine
claude mcp add feraterra -- uvx mcp-server-feraterra
```

Full documentation: **https://feraterra.app/docs**

## License

MIT (starter scripts & GitHub Actions workflow).
