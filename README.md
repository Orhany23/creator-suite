# OrhanLabs Creator Suite

Three 100% local-processing desktop studios for Windows:

- **ClipVault Studio Pro ($29)** — `v2.1` — Clip your own media sources, direct streams, and royalty-free/authorized footage into editor-ready H.264 MP4s (no DRM/paywall bypass)
- **VoxScribe AI Pro ($29)** — `v1.1` — Offline AI Transcription & Dynamic Subtitle Studio
- **FluxConvert Studio Pro ($19)** — `v1.1` — Universal Offline Media, Image & PDF Converter
- **All-Access Creator Suite Bundle ($49)** — All 3 Lifetime Pro Licenses (Regular `$77`, Save `$28`)

Live storefront: https://orhany23.github.io/creator-suite/

Support: yasliorhan26@gmail.com

## Downloads & SHA-256 Checksums (`v1.1.0`)

Release page: [GitHub Releases v1.1.0](https://github.com/Orhany23/creator-suite/releases/tag/v1.1.0) (previous release [`v1.0.0`](https://github.com/Orhany23/creator-suite/releases/tag/v1.0.0) remains available)

| App | Version | Asset | Size | SHA-256 |
| --- | --- | --- | --- | --- |
| ClipVault Studio | `v2.1` | [`ClipVault_Studio_Windows_v2.1.zip`](https://github.com/Orhany23/creator-suite/releases/download/v1.1.0/ClipVault_Studio_Windows_v2.1.zip) | `37.4 MB` | `49c9767a3ca0f1954dc07d4a057b254c21053ddff50f641800703d06e431dc10` |
| VoxScribe AI | `v1.1` | [`VoxScribe_AI_Windows_v1.1.zip`](https://github.com/Orhany23/creator-suite/releases/download/v1.1.0/VoxScribe_AI_Windows_v1.1.zip) | `122.5 MB` | `79cb55d81baccb899ad5612510c0cebb10fa00abe4b8cb31001af092f97feabd` |
| FluxConvert Studio | `v1.1` | [`FluxConvert_Studio_Windows_v1.1.zip`](https://github.com/Orhany23/creator-suite/releases/download/v1.1.0/FluxConvert_Studio_Windows_v1.1.zip) | `32.1 MB` | `4a35b7963c208ace5e10909272689f51140dc68f31788751edb9b036945de4dc` |

Verify downloaded archives against [`SHA256SUMS.txt`](SHA256SUMS.txt):

```bash
sha256sum -c SHA256SUMS.txt
```

```powershell
Get-FileHash .\ClipVault_Studio_Windows_v2.1.zip -Algorithm SHA256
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
- **License activation:** After purchase, paste your **Gumroad license key** (`XXXXXXXX-XXXXXXXX-XXXXXXXX-XXXXXXXX` — works for both single-app and `$49` Bundle purchases) or your **OrhanLabs Pro key** (`CVP-...`, `VXS-...`, or `FLX-...`) via the top-right **License** button with your email. Verified once online and sealed for offline startup.
- **Authorized use:** ClipVault Studio is for your own media sources, direct streams, and royalty-free/authorized footage only (no DRM/paywall bypass).
- **Updates & Billing:** Checkout, receipts, and global taxes are handled by **Gumroad** (Merchant of Record). Lifetime single-payment licenses include `v1.x / v2.x` updates with zero recurring fees.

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

## MoR-Compliant Productivity Storefront (`studio/`)

For strict Merchant-of-Record and app store reviews (Lemon Squeezy, Paddle, AppSumo Marketplace, Microsoft Store), **OrhanLabs Studio** provides an isolated 2-app storefront featuring only **VoxScribe AI Pro (`$29`)** and **FluxConvert Studio Pro (`$19`)** with its own standalone legal pages:

- **Storefront:** https://orhany23.github.io/creator-suite/studio/ (also redirected from `/studio.html`)
- **Policies:** [`studio/refund.html`](https://orhany23.github.io/creator-suite/studio/refund.html) · [`studio/terms.html`](https://orhany23.github.io/creator-suite/studio/terms.html) · [`studio/privacy.html`](https://orhany23.github.io/creator-suite/studio/privacy.html)

## Storefront Metadata, Policies & Distribution

- **Update-check manifest:** [`version.json`](version.json) (static JSON listing suite version, exact byte sizes, SHA-256 digests, download URLs, and TR/EN notes)
- **Standalone legal pages:** [Refund Policy (`refund.html`)](https://orhany23.github.io/creator-suite/refund.html) · [Terms of Use (`terms.html`)](https://orhany23.github.io/creator-suite/terms.html) · [Privacy Policy (`privacy.html`)](https://orhany23.github.io/creator-suite/privacy.html)
- **Package & store distribution:** [`bucket/`](bucket/) (Scoop manifests), [`distribution/winget/`](distribution/winget/) (WinGet v1.28.0 portable manifests), [`distribution/browser-stores/README.md`](distribution/browser-stores/README.md) (Chrome/Edge MV3 guide), [`distribution/scripts/publish_marketplaces.py`](distribution/scripts/publish_marketplaces.py)
- **SEO & routing:** [`robots.txt`](robots.txt), [`sitemap.xml`](sitemap.xml), and custom bilingual [`404.html`](404.html)
