# Discord Promo Pack — Q2PSX-PC (`v0.5.0` Launch)

Modeled on openQ4's DarkMatter Discord announcements and `.github/scripts/announce-release-discord.mjs`, adapted to Q2PSX-PC's voice and cobalt/orange visual identity.

---

## 1. DarkMatter Discord Announcement (`#announcements` / `#q2psx`)

**Recommended image attachment(s):**
- Single clean attachment: `.branding/promo/discord/q2psx_discord_4shot_mosaic.png` (`1600×900` 2×2 showcase)
- Or two-image combo: `.branding/promo/brand/q2psx_social_card_1200x630.png` + `.branding/promo/framed/q2psx_framed_crt_bloom_compare.png`

```markdown
🚀 **Q2PSX-PC 0.5.0 is live!**

Play **Hammerhead's 1999 PlayStation edition of Quake II** natively on modern PCs — written in C11 + SDL3, open source (GPLv2), with builds for **Windows x64, Linux x64, and macOS Apple silicon**.

Bring your own PlayStation disc or raw CUE/BIN image (`SLES-01534` PAL or `SLUS-00757` USA — no game data is included) and jump straight in through the built-in disc selector.

### Highlights
- 🖥️ **Modern presentation, authentic 15-bit core:** Resizable widescreen auto-FOV (or classic `--aspect 4:3`), optional **CRT emulation** and **scene-only bloom** (both off by default, HUD stays razor-sharp), retaining authentic PS1 affine texturing and RGB555 colour.
- 🎮 **Full campaign & 2–4 player local split-screen:** Campaign levels, mission computer orders, unit-end uplinks, STX movies, XA music, 44.1 kHz SPU audio, saves/quick-saves, mouse + WASD, gamepads with DualShock rumble patterns, and Deathmatch / Team Deathmatch / Versus split-screen.
- ⚡ **Faster everywhere in 0.5.0 (pixel-for-pixel identical):** Unlocked SSE2 & specialised 4-bit software rasteriser loops with bloom active, ~2.3× faster GPU CRT, ~2× faster CPU CRT, faster STX video decoding, and SSE2-vectorised CD-XA audio resampling.
- 🎯 **Native BFG10K & complete bump-list parity:** Console-exact BFG charge, muzzle launch, cell spend, and view kick, plus every remaining actor/projectile/mover collision query now runs on the console's frame-swapped bump list (with full mover crush damage across all players & creatures).
- 🛠️ **Launcher & gamepad polish:** Persisted disc images across F5/hot-plugs, clean filename glyph fallbacks, fixed launcher minimise handling, analog L2/R2 trigger hysteresis, and core bounds/UB fixes.

### Links
- **Download v0.5.0 (Windows / Linux / macOS):** https://github.com/themuffinator/Quake2-PSX-PC/releases/tag/v0.5.0
- **Repository & source:** https://github.com/themuffinator/Quake2-PSX-PC
- **Report a bug / share feedback:** https://github.com/themuffinator/Quake2-PSX-PC/issues

Feedback, disc reports (PAL & USA), and screenshots are always welcome!
```

---

## 2. External Retro / Quake / Source-Port Discord Servers (Medium Showcase)

Best for `#showcase`, `#releases`, `#source-ports`, or `#retro-pc` channels. Attach `.branding/promo/discord/q2psx_discord_4shot_mosaic.png`.

```markdown
**Q2PSX-PC 0.5.0** — a native PC recreation of **Hammerhead's 1999 PlayStation edition of Quake II** (Windows, Linux & macOS, GPLv2).

Hammerhead's PS1 release has its own multi-zone levels, coloured lighting & lens flares, pacing, and 4-player split-screen. Q2PSX-PC reads your own PS1 disc or raw CUE/BIN image (`SLES-01534` PAL / `SLUS-00757` USA; no game data included) and runs it natively without emulation:

- Widescreen auto-FOV or classic `4:3`, authentic 15-bit affine software renderer, optional **CRT + scene-only bloom**
- Full campaign, STX movies, XA music, 44.1 kHz SPU audio, quick-saves, mouse + keyboard, gamepads & DualShock rumble
- **2–4 player local split-screen** (Deathmatch, Team Deathmatch, Versus — local only, no netplay)
- **v0.5.0** adds native BFG10K charge/fire/kick & full frame-swapped bump-list parity, ~2.3× faster GPU CRT / ~2× faster CPU CRT / SSE2 bloom-split & XA audio speedups, and launcher/gamepad polish

**Downloads:** https://github.com/themuffinator/Quake2-PSX-PC/releases/tag/v0.5.0
**Source:** https://github.com/themuffinator/Quake2-PSX-PC
**Discord:** https://discord.gg/T32mFejwR4
```

---

## 3. Compact Drop-In Snippet (For Strict / Low-Noise Channels)

Attach `.branding/promo/brand/q2psx_social_card_1200x630.png`.

```markdown
**Q2PSX-PC 0.5.0** — native open-source PC recreation of Hammerhead's 1999 PlayStation **Quake II** (Windows/Linux/macOS, GPLv2). Reads your own PAL (`SLES-01534`) or USA (`SLUS-00757`) PS1 disc/CUE+BIN (no game data included). Widescreen or 4:3, optional CRT + scene bloom, mouse/KB + gamepad rumble, full campaign + 4-player local split-screen.
Download: https://github.com/themuffinator/Quake2-PSX-PC/releases/tag/v0.5.0 · Discord: https://discord.gg/T32mFejwR4
```

---

## 4. Automated Webhook Embed (`discord-release-embed.json`)

[`discord-release-embed.json`](discord-release-embed.json) mirrors openQ4's `.github/scripts/announce-release-discord.mjs` embed layout:
- **Username:** `Q2PSX-PC Releases`
- **Embed accent colour:** `#4363C7` (`4416455` — Q2PSX-PC cobalt from `docs/design/tokens.json`)
- **Fields:** Version (`v0.5.0`), Platforms (`Windows x64`, `Linux x64`, `macOS Apple silicon`), Licence (`GPLv2 · Bring your own PS1 disc`), and direct Downloads links.
- **Attachments:** When posting via `curl` / webhook multipart form-data, attach `.branding/promo/discord/q2psx_discord_embed_card.png` as `q2psx_discord_embed_card.png` (referenced by `attachment://q2psx_discord_embed_card.png` in the JSON) and optionally set `avatar_url` to a hosted copy of `.branding/promo/brand/q2psx_avatar_square.png`.

Example PowerShell webhook post (replace `<WEBHOOK_URL>`):

```powershell
curl.exe -X POST "<WEBHOOK_URL>" `
  -F "payload_json=<docs/promo/discord-release-embed.json" `
  -F "files[0]=@.branding/promo/discord/q2psx_discord_embed_card.png;filename=q2psx_discord_embed_card.png"
```
