# OrhanLabs Creator Suite

Three 100% local-processing desktop studios for Windows:

- **ClipVault Studio Pro ($29)** — `v2.0` — Clip your own media sources, direct streams, and royalty-free/authorized footage into editor-ready H.264 MP4s (no DRM/paywall bypass)
- **VoxScribe AI Pro ($29)** — `v1.0` — Offline AI Transcription & Dynamic Subtitle Studio
- **FluxConvert Studio Pro ($19)** — `v1.0` — Universal Offline Media, Image & PDF Converter
- **All-Access Creator Suite Bundle ($49)** — All 3 Lifetime Pro Licenses (Regular `$77`, Save `$28`)

Live storefront: https://orhany23.github.io/creator-suite/

Support: yasliorhan26@gmail.com

## Downloads & SHA-256 Checksums (`v1.0.0`)

Release page: [GitHub Releases v1.0.0](https://github.com/Orhany23/creator-suite/releases/tag/v1.0.0)

| App | Version | Asset | Size | SHA-256 |
| --- | --- | --- | --- | --- |
| ClipVault Studio | `v2.0` | [`ClipVault_Studio_Windows_v2.0.zip`](https://github.com/Orhany23/creator-suite/releases/download/v1.0.0/ClipVault_Studio_Windows_v2.0.zip) | `34.8 MB` | `35209d13b2d667632509e8d0d1957d64b039a28f848fb23a4e4f0a07f6ee9eeb` |
| VoxScribe AI | `v1.0` | [`VoxScribe_AI_Windows_v1.0.zip`](https://github.com/Orhany23/creator-suite/releases/download/v1.0.0/VoxScribe_AI_Windows_v1.0.zip) | `117.7 MB` | `cfbc034851c4110c13936b699c20b2b13d24fc167d94531e735ff3b74a4ab178` |
| FluxConvert Studio | `v1.0` | [`FluxConvert_Studio_Windows_v1.0.zip`](https://github.com/Orhany23/creator-suite/releases/download/v1.0.0/FluxConvert_Studio_Windows_v1.0.zip) | `29.6 MB` | `051efa01f38281404f167979e9cb250817ecf4583656c4b3014b3afe03c97134` |

Verify downloaded archives against [`SHA256SUMS.txt`](SHA256SUMS.txt):

```bash
sha256sum -c SHA256SUMS.txt
```

```powershell
Get-FileHash .\ClipVault_Studio_Windows_v2.0.zip -Algorithm SHA256
```

## Scoop Bucket (Windows)

```powershell
scoop bucket add orhanlabs https://github.com/Orhany23/creator-suite
scoop install orhanlabs/clipvault-studio orhanlabs/voxscribe-ai orhanlabs/fluxconvert-studio
```

## System Requirements

- **OS:** Windows 10 / 11 (64-bit)
- **Packaging:** Portable `.zip` archive — extract to a folder and launch (no admin installer required)
- **Memory & GPU:** 8 GB+ RAM recommended for VoxScribe AI (`faster-whisper`); optional NVIDIA GPU acceleration (CUDA) supported

## Windows SmartScreen & License Activation

- **SmartScreen notice:** Because standalone indie builds are not EV code-signed, Windows SmartScreen may show a warning on first launch. Click **More info → Run anyway** (TR: **Ek bilgi → Yine de çalıştır**). You can verify archive integrity with the SHA-256 digests above.
- **License activation:** After purchase, copy your license key (`CVP-...`, `VXS-...`, or `FLX-...`), click the top-right **License** button inside the app, enter your email and key, and Pro unlocks immediately.
- **Authorized use:** ClipVault Studio is for your own media sources, direct streams, and royalty-free/authorized footage only (no DRM/paywall bypass).
- **Updates & Billing:** Checkout, receipts, and global taxes are handled by **Gumroad** and **Polar.sh** (Merchant of Record). Lifetime single-payment licenses include `v1.x / v2.x` updates with zero recurring fees.

## Live Storefronts & Distribution Channels

- **Gumroad (Live Checkout):**
  - All-Access Bundle (`$49`): https://yasliorhan.gumroad.com/l/orhanlabs-bundle
  - ClipVault Studio Pro (`$29`): https://yasliorhan.gumroad.com/l/orhanlabs-clipvault
  - VoxScribe AI Pro (`$29`): https://yasliorhan.gumroad.com/l/orhanlabs-voxscribe
  - FluxConvert Studio Pro (`$19`): https://yasliorhan.gumroad.com/l/orhanlabs-fluxconvert
- **itch.io (Free Trial & External ZIP Downloads):**
  - VoxScribe AI: https://orhany23.itch.io/voxscribe-ai-offline-ai-subtitles-transcription-studio
  - FluxConvert Studio: https://orhany23.itch.io/fluxconvert-studio-offline-video-916-reels-heic-pdf-converter
  - ClipVault Studio: https://orhany23.itch.io/clipvault-studio-smart-media-clipping-editor-ready-h264-mp4-studio
- **Microsoft WinGet (Pending PR Review):**
  - `OrhanLabs.VoxScribeAI` (`1.0.0`): https://github.com/microsoft/winget-pkgs/pull/518698
  - `OrhanLabs.FluxConvertStudio` (`1.0.0`): https://github.com/microsoft/winget-pkgs/pull/518699
- **Polar.sh:** Checkout links preserved in `config.js` under `marketplaceUrls.polar` (account review pending).

## Storefront Metadata, Policies & Distribution

- **Update-check manifest:** [`version.json`](version.json) (static JSON listing suite version, exact byte sizes, SHA-256 digests, download URLs, and TR/EN notes)
- **Standalone legal pages:** [Refund Policy (`refund.html`)](https://orhany23.github.io/creator-suite/refund.html) · [Terms of Use (`terms.html`)](https://orhany23.github.io/creator-suite/terms.html) · [Privacy Policy (`privacy.html`)](https://orhany23.github.io/creator-suite/privacy.html)
- **Package & store distribution:** [`bucket/`](bucket/) (Scoop manifests), [`distribution/winget/`](distribution/winget/) (WinGet v1.9.0 portable manifests), [`distribution/browser-stores/README.md`](distribution/browser-stores/README.md) (Chrome/Edge MV3 guide), [`distribution/scripts/publish_marketplaces.py`](distribution/scripts/publish_marketplaces.py)
- **SEO & routing:** [`robots.txt`](robots.txt), [`sitemap.xml`](sitemap.xml), and custom bilingual [`404.html`](404.html)
