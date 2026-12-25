#!/usr/bin/env python3
"""Sync OrhanLabs Creator Suite products to Gumroad and Polar.sh using stdlib urllib.request.

Environment variables (no tokens are hardcoded):
  GUMROAD_ACCESS_TOKEN  - Gumroad API v2 access token (optional)
  POLAR_ACCESS_TOKEN    - Polar.sh Organization Access Token (optional)

Usage:
  python3 distribution/scripts/publish_marketplaces.py --dry-run
  python3 distribution/scripts/publish_marketplaces.py --target all
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

PRODUCTS = [
    {
        "slug": "bundle",
        "name": "OrhanLabs Creator Suite — All-Access Bundle (3 Windows Apps)",
        "price_cents": 4900,
        "polar_id": "4e75d8e1-0cb8-4094-910c-f963fd94f304",
        "description": (
            "Lifetime Pro licenses for all 3 offline Windows 64-bit studios (reg. $77, save $28): "
            "ClipVault Studio v2.0 (clip your own media sources, direct streams, and royalty-free/"
            "authorized footage into editor-ready H.264 MP4s; no DRM/paywall bypass), VoxScribe AI "
            "v1.0 (offline faster-whisper transcription & burned-in subtitles), and FluxConvert Studio "
            "v1.0 (WhatsApp/Discord compression, 9:16 blurred Reels, -14 LUFS audio, HEIC & PDF tools). "
            "100% local processing. v1.x/v2.x updates included. 14-day refund policy: "
            "https://orhany23.github.io/creator-suite/refund.html"
        ),
    },
    {
        "slug": "clipvault",
        "name": "ClipVault Studio Pro (v2.0) — Windows",
        "price_cents": 2900,
        "polar_id": "dcd8f8f1-03c0-432e-8743-b9a53103440b",
        "description": (
            "Clip your own media sources, direct streams, and royalty-free/authorized footage via the "
            "browser badge or Ctrl+Shift+D, trim pre-download (00:45-01:15), and export editor-ready "
            "H.264 + AAC MP4s, 320 kbps MP3, WAV, or .SRT locally on Windows. Does NOT bypass DRM or "
            "paywalls. Lifetime single-payment Pro license (CVP-...) with v2.x updates included. "
            "Terms: https://orhany23.github.io/creator-suite/terms.html"
        ),
    },
    {
        "slug": "voxscribe",
        "name": "VoxScribe AI Pro (v1.0) — Windows",
        "price_cents": 2900,
        "polar_id": "200ed0bc-239c-43ab-b200-088ec1a869e9",
        "description": (
            "100% offline AI transcription and dynamic subtitle studio powered by local faster-whisper "
            "(Turkish & 90+ languages). Zero cloud uploads, zero API fees. Export .SRT, Reels/Shorts "
            "captions, and burned-in MP4 videos. Lifetime Pro license (VXS-...) with v1.x updates "
            "included. Privacy: https://orhany23.github.io/creator-suite/privacy.html"
        ),
    },
    {
        "slug": "fluxconvert",
        "name": "FluxConvert Studio Pro (v1.0) — Windows",
        "price_cents": 1900,
        "polar_id": "e783625b-5140-4ae0-a912-afb18693630d",
        "description": (
            "100% offline universal drag-and-drop converter for Windows. Compress video for WhatsApp "
            "and Discord, reframe 16:9 clips to blurred-fill 9:16 Reels, normalize audio to -14 LUFS, "
            "convert iPhone HEIC to JPG/WebP/PNG/ICO, and merge PDFs locally. Lifetime Pro license "
            "(FLX-...) with v1.x updates included. Store: https://orhany23.github.io/creator-suite/"
        ),
    },
]


def _http_json(url: str, *, method: str, data: bytes | None, headers: dict[str, str]) -> dict:
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def sync_gumroad(token: str | None, dry_run: bool) -> list[dict]:
    results = []
    endpoint = "https://api.gumroad.com/v2/products"
    for item in PRODUCTS:
        form = {
            "name": item["name"],
            "description": item["description"],
            "price": str(item["price_cents"]),
            "custom_permalink": f"orhanlabs-{item['slug']}",
            "require_shipping": "false",
            "published": "false",
        }
        if dry_run:
            results.append({"platform": "gumroad", "method": "POST", "url": endpoint, "payload": form})
            continue
        if not token:
            raise RuntimeError("GUMROAD_ACCESS_TOKEN is not set in environment")
        encoded = urllib.parse.urlencode(form).encode("utf-8")
        resp = _http_json(
            endpoint,
            method="POST",
            data=encoded,
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/x-www-form-urlencoded",
                "Accept": "application/json",
            },
        )
        results.append({"platform": "gumroad", "slug": item["slug"], "success": resp.get("success")})
    return results


def sync_polar(token: str | None, dry_run: bool) -> list[dict]:
    results = []
    for item in PRODUCTS:
        endpoint = f"https://api.polar.sh/v1/products/{item['polar_id']}"
        payload = {"name": item["name"], "description": item["description"]}
        if dry_run:
            results.append({"platform": "polar", "method": "PATCH", "url": endpoint, "payload": payload})
            continue
        if not token:
            raise RuntimeError("POLAR_ACCESS_TOKEN is not set in environment")
        resp = _http_json(
            endpoint,
            method="PATCH",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
        )
        results.append({"platform": "polar", "slug": item["slug"], "id": resp.get("id")})
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Publish/sync OrhanLabs Creator Suite marketplace listings.")
    parser.add_argument("--target", choices=("all", "gumroad", "polar"), default="all")
    parser.add_argument("--dry-run", action="store_true", help="Print planned HTTP requests without calling APIs")
    args = parser.parse_args()

    out = []
    try:
        if args.target in ("all", "gumroad"):
            out.extend(sync_gumroad(os.environ.get("GUMROAD_ACCESS_TOKEN"), args.dry_run))
        if args.target in ("all", "polar"):
            out.extend(sync_polar(os.environ.get("POLAR_ACCESS_TOKEN"), args.dry_run))
    except urllib.error.HTTPError as exc:
        print(f"HTTP error {exc.code}: {exc.reason}", file=sys.stderr)
        return 1
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(json.dumps({"dry_run": args.dry_run, "operations": out}, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
