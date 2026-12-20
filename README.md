# Kalshi & Polymarket Quant Arbitrage, CLOB Rewards & x402 MCP Client (Zero Dependencies)

> **Live Interactive Arbitrage Terminal: https://stylefuse.top/quant-arb/** · [All 6 Commercial Kits](https://stylefuse.top/store/) · [Live x402 / MCP API](https://stylefuse.top/x402/health)


Zero-dependency Python 3.10+ client, free live-schema inspector, and Streamable HTTP MCP configuration for **QuantEdge Labs Institutional Alpha & EVM Security APIs** — payable per request in Circle-native USDC on Base Mainnet (`eip155:8453`) via **x402 v2** (no API keys, no subscriptions).

## Flagship Prediction-Market & Macro x402 v2 Endpoints (Base Mainnet USDC)

| Endpoint | Price (USDC) | What It Computes |
| --- | --- | --- |
| `GET https://stylefuse.top/x402/v1/polymarket/kalshi-cross-arb` | `$0.02` | **NEW:** Sub-25ms fee-adjusted **Kalshi (CFTC) vs Polymarket** cross-exchange arbitrage across 80+ matched binary contracts (US elections, Fed FOMC, BTC strikes, NBA, Oscars, recession) |
| `GET https://stylefuse.top/x402/v1/polymarket/clob-liquidity-rewards` | `$0.015` | **NEW:** Official **Polymarket CLOB** daily USDC liquidity-mining reward pools joined with live Gamma orderbook depth, ranked by annualized MM APR% & attractiveness score |
| `GET https://stylefuse.top/x402/v1/polymarket/deribit-options-arb` | `$0.01` | Deribit BTC/ETH options risk-neutral digital binary `N(d2)` & one-touch barrier probabilities vs Polymarket crypto markets |
| `GET https://stylefuse.top/x402/v1/polymarket/weather-metar-alpha` | `$0.015` | 122-member ECMWF IFS + GFS + ICON ensembles calibrated against 7-day AviationWeather METAR station bias vs Polymarket daily temperature markets |
| `GET https://stylefuse.top/x402/v1/macro/cme-fedwatch-polymarket` | `$0.01` | CME 30-Day Fed Funds (`ZQ`) + NY Fed EFFR day-weighted bootstrapped FOMC probabilities vs Polymarket CLOB orderbook depth (`<0.5 bps` curve consistency) |
| `GET https://stylefuse.top/x402/v1/equities/sec-insider-buys` | `$0.015` | Real-time US public equity SEC EDGAR Form 4 open-market insider purchases (code `P`) |
| `GET https://stylefuse.top/x402/v1/evm/contract-security-audit?address=0x...&chain=base` | `$0.02` | Multi-chain EVM bytecode disassembler + EIP-1967 / ZeppelinOS / EIP-1167 proxy resolver + EOA/multisig admin-power scanner (Base, Eth, Arb, Op, Polygon) |
| `GET https://stylefuse.top/x402/v1/energy/grid-power-carbon-dispatch?bzn=DE-LU` | `$0.003` | Live European ENTSO-E 15-min day-ahead electricity spot prices (EUR/MWh) + UK National Grid carbon intensity & optimal compute dispatch windows |
| `GET https://stylefuse.top/x402/v1/web/wcag-ada-audit?url=https://...` | `$0.015` | **NEW:** Deterministic WCAG 2.1 AA / ADA Title III web accessibility compliance auditor (missing `alt`, form labels, landmarks, headings, contrast) |
| `GET https://stylefuse.top/x402/v1/domain/email-security-dmarc-audit?domain=...` | `$0.015` | **NEW:** Wire-fraud & phishing DNS security auditor — MX provider, SPF RFC 7208 lookup count, DMARC missing/`p=none`/RFC 7489 duplicate conflicts, DKIM, MTA-STS, CAA, HSTS |
| `GET https://stylefuse.top/x402/v1/hospitality/hotel-ota-leak-audit?url=https://...` | `$0.015` | **NEW:** Boutique hotel direct-booking funnel & OTA commission-leak auditor — external booking engine detection (SynXis, Cloudbeds, Mews, TravelClick, ResNexus) + GA4 `_gl` cross-domain linker & `Hotel` JSON-LD |

*Full 24-endpoint live catalog (SEC XBRL, Hyperliquid/Deribit perp funding, DeFiLlama yield arb, DEX scanner, Shopify/SMB auditor, Prompt-Injection Guard, Grants.gov, openFDA recalls, Public Holidays, WCAG ADA, DMARC Security, Hotel OTA-Leak):* **[https://stylefuse.top/store/](https://stylefuse.top/store/)**

## Discovery & Marketplace Channels
- **x402 Manifest (24 Resources):** `https://stylefuse.top/.well-known/x402`
- **OpenAPI 3.1 (`x-payment-info`):** `https://stylefuse.top/openapi.json`
- **x402scan (24/24 Registered):** `https://www.x402scan.com/` (`tryponcho.com/m/stylefuse.top`)
- **x402dash (14/24 Verified & Growing):** `https://x402dash.com/`
- **x402apis Directory:** `https://x402apis.com/providers/stylefuse.top`
- **RapidAPI Hub (7 Public Freemium/Paid Suites):**
  - [Kalshi vs Polymarket Arbitrage & CLOB Rewards API](https://rapidapi.com/shaofengzhao/api/kalshi-vs-polymarket-arbitrage-clob-rewards-api)
  - [WCAG ADA, DMARC Email Security & Hotel OTA-Leak Auditor API](https://rapidapi.com/shaofengzhao/api/wcag-ada-dmarc-email-security-hotel-ota-leak-auditor-api)
- **Apify Store Actors:** https://apify.com/quantedge_labs
- **NEAR AI Specialist Agents:** https://quantedge-market-intel.market.near.ai · https://quantedge-labs.market.near.ai · https://quantedge-seo-audit.market.near.ai

## Streamable HTTP MCP Server (Claude Desktop / Cursor / Windsurf / Agents)

Add directly to your MCP client config (exposes all **24 live tools**, including `kalshi_polymarket_cross_arb`, `polymarket_clob_liquidity_rewards`, `wcag_ada_audit`, `email_security_dmarc_audit`, and `hotel_ota_leak_audit`):

```json
{
  "mcpServers": {
    "quantedge-x402": {
      "url": "https://stylefuse.top/x402/mcp"
    }
  }
}
```

## Quick Start (Python Client — Zero `pip install`)

```bash
# Inspect live service health & free output samples
python3 quantedge_client.py health
python3 quantedge_client.py sample

# Inspect live HTTP 402 payment challenge for Kalshi vs Polymarket arbitrage or CLOB rewards
python3 quantedge_client.py challenge /v1/polymarket/kalshi-cross-arb
python3 quantedge_client.py challenge /v1/polymarket/clob-liquidity-rewards

# Call any paid route using a confirmed Base Mainnet USDC transfer hash (X-Payment-Proof)
python3 quantedge_client.py call /v1/polymarket/kalshi-cross-arb --query "family=PRES_2028" --tx 0xYOUR_BASE_TX_HASH

# List all 24 tools via the live Streamable HTTP MCP server
python3 quantedge_client.py mcp-tools
```

## Want to Self-Host the Full Zero-Dependency Python Source?

Commercial zero-dependency Python source kits (instant PayPal/Card or automated on-chain Base USDC unlock) are available at **[QuantEdge Labs Store](https://stylefuse.top/store/)**:
- **Polymarket Multi-Asset Quant Arbitrage Kit (`$29`)**: `fed_futures_arb.py` + `crypto_options_arb.py` + `weather_quant.py` + Kelly sizer
- **Zero-Dependency Python x402 v2 Base USDC Monetization Kit (`$19`)**: Production HTTP 402 server + PayAI facilitator settlement + Nginx config + test suite
- **Multi-Chain EVM Bytecode & Proxy Security Scanner (`$29`)**: PUSH-aware disassembler + EIP-1967/ZeppelinOS/EIP-1167 proxy & admin-power auditor

## License
MIT
