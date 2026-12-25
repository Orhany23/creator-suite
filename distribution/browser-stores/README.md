# Browser Extension Store Guide — ClipVault Browser Companion (MV3)

This guide covers packaging and submitting the **ClipVault Browser Companion** (Manifest V3) to **Chrome Web Store** and **Microsoft Edge Add-ons**.

## 1. Source Location & Packaging

The extension lives inside the private `Orhany23/clipvault-studio` repository under `extension/`:

- `manifest.json` (Manifest V3)
- `background.js`, `content.js`
- `popup.html`, `popup.css`, `popup.js`
- `icons/icon16.png`, `icon32.png`, `icon48.png`, `icon128.png`

Package a store-ready archive (do **not** include the outer parent folder):

```powershell
Set-Location extension
Compress-Archive -Path manifest.json, background.js, content.js, popup.html, popup.css, popup.js, icons -DestinationPath ..\clipvault-companion-mv3.zip -Force
```

## 2. Chrome Web Store Submission Checklist

1. Developer Console: <https://chrome.google.com/webstore/devconsole> (one-time \$5 developer registration).
2. Upload `clipvault-companion-mv3.zip`.
3. **Store Listing Copy (AUP-compliant):**
   - **Summary:** Send your own media sources, direct streams, and authorized footage to ClipVault Studio Desktop (local `127.0.0.1`). No DRM/paywall bypass.
   - **Homepage:** `https://orhany23.github.io/creator-suite/`
   - **Privacy Policy:** `https://orhany23.github.io/creator-suite/privacy.html`
   - **Support:** `yasliorhan26@gmail.com`
4. **Single-Purpose & Permission Justifications:**
   - **Single purpose:** Detect user-selected media links on the active page and forward them to the user's local ClipVault Studio Windows companion (`http://127.0.0.1:47820`).
   - `activeTab` / `scripting` / host permissions: Show the optional floating badge and read the current page's media hint URL only when the user invokes ClipVault.
   - `cookies` (if requested): Passed strictly to `http://127.0.0.1:47820` on the user's own PC for authenticated personal/authorized sessions; never sent to any external server.
   - `storage`: Persist user UI preferences (badge visibility, port).
5. **Privacy Disclosures:** Declare **0** data sent to remote servers (all communication stays on loopback `127.0.0.1`).
6. **Assets required:** 128×128 icon (`icons/icon128.png`), at least 1 screenshot (`1280×800` or `640×400`), optional small promo tile (`440×280`).

## 3. Microsoft Edge Add-ons Submission Checklist

1. Partner Center: <https://partner.microsoft.com/dashboard/microsoftedge> (free developer registration).
2. Reuse the exact same `clipvault-companion-mv3.zip` archive (Chromium MV3 compatible).
3. Copy the AUP-compliant listing text, privacy URL (`https://orhany23.github.io/creator-suite/privacy.html`), and permission justifications above.
4. In **Notes for Certification**, explain that the extension pairs with the optional Windows desktop app (`https://orhany23.github.io/creator-suite/`) over `http://127.0.0.1:47820` and strictly does not bypass DRM or paywalls.
