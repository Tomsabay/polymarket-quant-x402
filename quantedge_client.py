#!/usr/bin/env python3
"""Zero-dependency Python 3.10+ CLI client for QuantEdge Labs x402 v2 & MCP endpoints."""
from __future__ import annotations

import argparse
import base64
import json
import sys
import urllib.error
import urllib.request

BASE_URL = "https://stylefuse.top/x402"


def _req(url: str, method: str = "GET", headers: dict | None = None, body: dict | None = None) -> tuple[int, dict]:
    data = json.dumps(body).encode("utf-8") if body is not None else None
    hdrs = {"User-Agent": "quantedge-x402-client/1.0", **(headers or {})}
    if data is not None:
        hdrs.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=data, headers=hdrs, method=method)
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status, json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", "ignore")
        try:
            return e.code, json.loads(raw)
        except Exception:
            return e.code, {"raw": raw}


def main() -> None:
    ap = argparse.ArgumentParser(description="QuantEdge Labs x402 v2 & MCP client")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("health")
    sub.add_parser("sample")
    sub.add_parser("mcp-tools")

    ch = sub.add_parser("challenge")
    ch.add_argument("route", help="e.g. /v1/macro/cme-fedwatch-polymarket")
    ch.add_argument("--query", default="")

    cl = sub.add_parser("call")
    cl.add_argument("route", help="e.g. /v1/macro/cme-fedwatch-polymarket")
    cl.add_argument("--query", default="")
    cl.add_argument("--tx", required=True, help="Confirmed Base Mainnet USDC transfer tx hash (0x...)")

    args = ap.parse_args()
    if args.cmd == "health":
        s, d = _req(f"{BASE_URL}/health")
    elif args.cmd == "sample":
        s, d = _req(f"{BASE_URL}/sample")
    elif args.cmd == "mcp-tools":
        s, d = _req(f"{BASE_URL}/mcp", method="POST", body={"jsonrpc": "2.0", "id": 1, "method": "tools/list"})
    elif args.cmd == "challenge":
        q = f"?{args.query}" if args.query else ""
        s, d = _req(f"{BASE_URL}{args.route}{q}")
    elif args.cmd == "call":
        q = f"?{args.query}" if args.query else ""
        proof = base64.urlsafe_b64encode(json.dumps({"transaction_hash": args.tx}).encode()).decode()
        s, d = _req(f"{BASE_URL}{args.route}{q}", headers={"X-Payment-Proof": proof})
    else:
        sys.exit(1)

    print(f"HTTP {s}")
    print(json.dumps(d, indent=2))


if __name__ == "__main__":
    main()
