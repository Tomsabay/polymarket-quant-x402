# Polymarket Quant Alpha & x402 MCP Client (Zero Dependencies)

> **Live Interactive Arbitrage Terminal: https://stylefuse.top/quant-arb/** · [All 6 Commercial Kits](https://stylefuse.top/store/) · [Live x402 / MCP API](https://stylefuse.top/x402/health)


Zero-dependency Python 3.10+ client, free live-schema inspector, and Streamable HTTP MCP configuration for **QuantEdge Labs Institutional Alpha & EVM Security APIs** — payable per request in Circle-native USDC on Base Mainnet (`eip155:8453`) via **x402 v2** (no API keys, no subscriptions).

## Live x402 v2 Endpoints (Base Mainnet USDC)

| Endpoint | Price | What It Computes |
| --- | --- | --- |
| `GET https://stylefuse.top/x402/v1/macro/cme-fedwatch-polymarket` | `$0.01` | CME 30-Day Fed Funds (`ZQ`) + NY Fed EFFR day-weighted bootstrapped FOMC probabilities vs Polymarket CLOB orderbook depth (`<0.5 bps` curve consistency) |
| `GET https://stylefuse.top/x402/v1/polymarket/deribit-options-arb` | `$0.01` | Deribit BTC/ETH options risk-neutral digital binary `N(d2)` & one-touch barrier probabilities vs Polymarket crypto markets |
| `GET https://stylefuse.top/x402/v1/polymarket/weather-metar-alpha` | `$0.015` | 122-member ECMWF IFS + GFS + ICON ensembles calibrated against 7-day AviationWeather METAR station bias vs Polymarket temperature markets |
| `GET https://stylefuse.top/x402/v1/evm/contract-security-audit?address=0x...&chain=base` | `$0.02` | Multi-chain EVM bytecode disassembler + EIP-1967 / ZeppelinOS / EIP-1167 proxy resolver + EOA/multisig admin-power scanner (Base, Eth, Arb, Op, Polygon) |
| `GET https://stylefuse.top/x402/v1/leads/startup-launches` | `$0.015` | Fresh Product Hunt & Show HN launches enriched with MX-verified founder emails & launch video detection |

- **Discovery Manifest:** `https://stylefuse.top/.well-known/x402`
- **OpenAPI 3.1 (`x-payment-info`):** `https://stylefuse.top/openapi.json`
- **Free Live Schema Samples:** `https://stylefuse.top/x402/sample`
- **Health & Cache Status:** `https://stylefuse.top/x402/health`
- **Apify Store Actors:** https://apify.com/quantedge_labs

## Streamable HTTP MCP Server (Claude Desktop / Cursor / Windsurf / Agents)

Add directly to your MCP client config:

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

# Inspect live HTTP 402 payment challenge for any route
python3 quantedge_client.py challenge /v1/macro/cme-fedwatch-polymarket

# Call a paid route using an existing Base Mainnet USDC transfer hash (X-Payment-Proof)
python3 quantedge_client.py call /v1/evm/contract-security-audit --query "address=0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913&chain=base" --tx 0xYOUR_BASE_TX_HASH

# List tools via the live Streamable HTTP MCP server
python3 quantedge_client.py mcp-tools
```

## Want to Self-Host the Full Zero-Dependency Python Source?

Full commercial source kits (zero external `pip` packages, zero paid API keys) are available with instant delivery (PayPal/Card or automated on-chain Base USDC unlock) at **[QuantEdge Labs Store](https://stylefuse.top/store/)**:

- **Polymarket Multi-Asset Quant Arbitrage Kit (`$29`)**: Full `fed_futures_arb.py` + `crypto_options_arb.py` + `weather_quant.py` + Kelly sizer
- **Zero-Dependency Python x402 v2 Base USDC Monetization Kit (`$19`)**: Production HTTP 402 server + PayAI facilitator settlement + Nginx 32k buffer fix + test suite
- **Multi-Chain EVM Bytecode & Proxy Security Scanner (`$29`)**: Full PUSH-aware disassembler + EIP-1967/ZeppelinOS/EIP-1167 proxy & admin-power auditor

## License
MIT
