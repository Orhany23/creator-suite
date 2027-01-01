#!/usr/bin/env python3
"""Sync OrhanLabs Creator Suite products to Gumroad using stdlib urllib.request.

Environment variables (no tokens are hardcoded):
  GUMROAD_ACCESS_TOKEN  - Gumroad API v2 access token

Usage:
  python3 distribution/scripts/publish_marketplaces.py --dry-run
  python3 distribution/scripts/publish_marketplaces.py --target gumroad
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
        "description": (
            "Lifetime Pro licenses for all 3 offline Windows 64-bit studios (reg. $77, save $28): "
            "ClipVault Studio v2.1 (clip your own media sources, direct streams, and royalty-free/"
            "authorized footage into editor-ready H.264 MP4s; no DRM/paywall bypass), VoxScribe AI "
            "v1.1 (offline faster-whisper transcription & burned-in subtitles), and FluxConvert Studio "
            "v1.1 (WhatsApp/Discord compression, 9:16 blurred Reels, -14 LUFS audio, HEIC & PDF tools). "
            "100% local processing with automatic Gumroad license key verification. v1.x/v2.x updates "
            "included. 14-day refund policy: https://orhany23.github.io/creator-suite/refund.html"
        ),
    },
    {
        "slug": "clipvault",
        "name": "ClipVault Studio Pro (v2.1) — Windows",
        "price_cents": 2900,
        "description": (
            "Clip your own media sources, direct streams, and royalty-free/authorized footage via the "
            "browser badge or Ctrl+Shift+D, trim pre-download (00:45-01:15), and export editor-ready "
            "H.264 + AAC MP4s, 320 kbps MP3, WAV, or .SRT locally on Windows. Does NOT bypass DRM or "
            "paywalls. Lifetime single-payment Pro license (automatic Gumroad key + CVP-...) with v2.x "
            "updates included. Terms: https://orhany23.github.io/creator-suite/terms.html"
        ),
    },
    {
        "slug": "voxscribe",
        "name": "VoxScribe AI Pro (v1.1) — Windows",
        "price_cents": 2900,
        "description": (
            "100% offline AI transcription and dynamic subtitle studio powered by local faster-whisper "
            "(Turkish & 90+ languages). Zero cloud uploads, zero API fees. Export .SRT, Reels/Shorts "
            "captions, and burned-in MP4 videos. Lifetime Pro license (automatic Gumroad key + VXS-...) "
            "with v1.x updates included. Privacy: https://orhany23.github.io/creator-suite/studio/privacy.html"
        ),
    },
    {
        "slug": "fluxconvert",
        "name": "FluxConvert Studio Pro (v1.1) — Windows",
        "price_cents": 1900,
        "description": (
            "100% offline universal drag-and-drop converter for Windows. Compress video for WhatsApp "
            "and Discord, reframe 16:9 clips to blurred-fill 9:16 Reels, normalize audio to -14 LUFS, "
            "convert iPhone HEIC to JPG/WebP/PNG/ICO, and merge PDFs locally. Lifetime Pro license "
            "(automatic Gumroad key + FLX-...) with v1.x updates included. "
            "Store: https://orhany23.github.io/creator-suite/studio/"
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


def main() -> int:
    parser = argparse.ArgumentParser(description="Publish/sync OrhanLabs Creator Suite Gumroad listings.")
    parser.add_argument("--target", choices=("gumroad",), default="gumroad")
    parser.add_argument("--dry-run", action="store_true", help="Print planned HTTP requests without calling APIs")
    args = parser.parse_args()

    out = []
    try:
        if args.target == "gumroad":
            out.extend(sync_gumroad(os.environ.get("GUMROAD_ACCESS_TOKEN"), args.dry_run))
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
