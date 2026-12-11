# ModDB Promo Pack — Q2PSX-PC

Complete setup copy for creating the **Q2PSX-PC** ModDB profile, uploading curated artwork/screenshots, and publishing the `v0.5.0` launch news article.

**Status:** the profile is live at <https://www.moddb.com/mods/q2psx-pc> (created 8 Dec 2026, owned by the DarkMatter QUAKE group; **Go Live** pressed the same day). Everything in sections 1 to 6 is in place: profile metadata and description, the three form images, the captioned six-image gallery, the section 5 theme, the three `v0.5.0` builds, and the section 3 launch article ([published](https://www.moddb.com/mods/q2psx-pc/news/q2psx-pc-050-play-quake-ii-for-the-playstation-natively-on-pc) 8 Dec 2026 and released everywhere). The profile's own statistics, and the side-column **DOWNLOAD** button that depends on them, refresh on ModDB's schedule, so they lag a new file by some hours. The kit has no video yet; ModDB's videos tab stays empty until one exists.

---

## 1. ModDB Profile Metadata

| ModDB Field | Value |
| --- | --- |
| **Profile Name** | `Q2PSX-PC` |
| **Listing Type** | Mod (under **Quake II**) or Engine / Source Port |
| **Tagline / Summary** *(201 / 250 chars)* | `A native, open-source PC recreation of Hammerhead's 1999 PlayStation edition of Quake II. Reads your own PAL or USA PS1 disc with widescreen, 4-player local split-screen, and optional CRT & bloom.` |
| **Platforms** | Windows (x64), Linux (x64), macOS (Apple silicon) |
| **Genre / Theme** | First-Person Shooter · Sci-Fi · Source Port / Recreation |
| **Players** | Single Player, Local Multiplayer (2–4 Player Split-Screen) |
| **Licence** | GNU General Public License v2 (GPLv2) — source code only; no game data included |
| **Homepage / GitHub** | `https://github.com/themuffinator/Quake2-PSX-PC` |
| **Downloads** | `https://github.com/themuffinator/Quake2-PSX-PC/releases/latest` |
| **Community Discord** | `https://discord.gg/T32mFejwR4` |
| **Issue Tracker** | `https://github.com/themuffinator/Quake2-PSX-PC/issues` |
| **Tags** | `quake2`, `psx`, `playstation`, `source-port`, `recreation`, `split-screen`, `boomer-shooter`, `open-source`, `crt`, `sdl3` |

---

## 2. ModDB Profile Description (About / Full Overview)

*(Paste into ModDB's description editor; standard headings, bold text, bullet lists, and links render cleanly in ModDB's editor.)*

```markdown
**Play Hammerhead's 1999 PlayStation edition of Quake II natively on modern PCs.**

**Q2PSX-PC** is an open-source (GPLv2) native PC recreation of **Quake II for the PlayStation**, written in C11 and SDL3. It reads your own PlayStation disc or disc image and runs the recreated game logic, 15-bit software renderer, and 44.1 kHz SPU/XA audio natively on **Windows, Linux, and macOS**.

> **Important:** Q2PSX-PC contains **no game data**. You must supply your own legally obtained PlayStation copy of Quake II (**Europe `SLES-01534`** or **USA `SLUS-00757`**). The original PC and Nintendo 64 versions are not supported.

---

### Why Play the PlayStation Edition?

Developed by Hammerhead in 1999, Quake II for the PlayStation is far more than a cut-down console port. Built on a bespoke multi-zone engine tailored for the PS1, it features:
- **Rebuilt campaign levels & encounters** with distinct pacing and multi-zone architecture.
- **Signature PS1 atmosphere:** bold cobalt and violet lighting, glowing industrial interiors, and native source-linked lens flares.
- **4-player local split-screen multiplayer** in Deathmatch, Team Deathmatch, and Versus.
- **Its own front end, mission briefings, and unit-end uplink sequences.**

---

### Key Features (`v0.5.0`)

- **Native PC & Modern Display Support:** Runs in a resizable window with `--aspect auto` expanded widescreen FOV, or traditional `--aspect 4:3` console proportions.
- **Authentic PlayStation Visuals + Optional Enhancements:** The software GPU deliberately retains affine texture mapping, ordered dithering, 15-bit RGB555 colour, and native PS1 lens flares. Optional **CRT emulation** (scanlines, phosphor grille, curvature) and **scene-only GPU bloom** (keeps HUD text sharp) are switchable under **OPTIONS → VIDEO OPTIONS** and off by default.
- **Full Campaign, Movies & Soundtrack:** Plays the single-player campaign, mission computer orders, `.STX` intro/outro films, XA music tracks, and 44.1 kHz SPU sound effects (Gaussian filtering + ADSR envelopes).
- **2–4 Player Local Split-Screen:** Deathmatch, Team Deathmatch, and Versus on one computer. Keyboard + mouse control player one with gamepads on players two through four (or `--gamepad-player-one` for all pads), complete with per-player controller profiles and pause ownership. *(Local only — network play is not available.)*
- **Mouse, Keyboard & DualShock Rumble:** Full WASD + mouse look, wheel weapon switching, quick-save/quick-load (`F9`/`F10`), automatic gamepad detection, and the console's own 16 DualShock vibration patterns.
- **Built-In Disc Selector:** Open `q2psx.exe` (or drag-and-drop a `.cue` onto it on Windows) to choose a disc image or optical CD drive. Remembers your last disc and explains clearly if a track file is missing or an unsupported disc is selected.
- **Disassembly-Driven Fidelity:** All six retail attract demos (three PAL, three USA) replay tick-for-tick against the discs' own code, with console-accurate weapon muzzle points, aim pitch, native BFG10K behaviour, complete frame-swapped bump-list collision, zone-gate persistence, and grenade timing.

---

### Quick Start

1. Download the latest release for **Windows x64**, **Linux x64**, or **macOS Apple silicon** from [GitHub Releases](https://github.com/themuffinator/Quake2-PSX-PC/releases/latest) and extract the entire archive into its own folder.
2. Open `q2psx.exe` on Windows (or run `./q2psx` from a terminal on Linux/macOS).
3. Select your disc in the built-in selector or click **BROWSE IMAGE** to choose your `.cue` file (**raw 2352-byte CUE + BIN** is recommended so music and films work; keep the `.cue` and every referenced `.bin` track together).
4. Click **START GAME** and select **START → SINGLE PLAYER → NEW GAME**.

Every release includes an offline **USER-GUIDE.html** covering controls, saves, local multiplayer, display options, command-line flags, and troubleshooting.

---

### Supported Disc Formats

- **CUE + BIN (Recommended):** Raw Mode 2 / 2352-byte images preserve XA music and STX films. Multi-file and multi-track CUEs are supported.
- **BIN / IMG:** Raw images supported (matching CUE used when present).
- **ISO:** Data supported, but 2048-byte ISOs lack the raw XA sectors needed for music and films.
- **Physical CD:** Supported on Windows and Linux (drive raw-sector compatibility varies).
- **Unsupported:** CHD, MDS/MDF, PBP (CCD/SUB sidecars are not parsed; open the associated raw IMG instead).

---

### Project Status & Known Limitations

Q2PSX-PC is an active work in progress toward `1.0.0`. Campaign and local multiplayer systems are implemented, with remaining differences documented in the repository's subsystem audits. Measurements that require retail PlayStation hardware (GPU scanout timing, final audio amplitude, movie A/V phase, and physical DualShock comparison) are tracked for post-1.0 qualification. Online/LAN multiplayer is not implemented, and the software renderer intentionally does not include a perspective-correct mode.

---

### Links & Community

- **Downloads (Windows / Linux / macOS):** https://github.com/themuffinator/Quake2-PSX-PC/releases/latest
- **Source Code & Audits (GPLv2):** https://github.com/themuffinator/Quake2-PSX-PC
- **DarkMatter Discord:** https://discord.gg/T32mFejwR4
- **Bug Reports:** https://github.com/themuffinator/Quake2-PSX-PC/issues

### Legal Notice

Q2PSX-PC is an independent open-source project licensed under the GNU General Public License, version 2. It is not affiliated with, endorsed by, or sponsored by id Software, Hammerhead, Activision, Bethesda, ZeniMax Media, or Sony. Quake II is a trademark of id Software LLC. No commercial game artwork, disc data, or redistributed fonts are included in the repository or release downloads.
```

---

## 3. Launch News Article — `Q2PSX-PC 0.5.0 Released`

**Article Title:** `Q2PSX-PC 0.5.0 — Play Quake II for the PlayStation Natively on PC`
**Published:** [8 Dec 2026](https://www.moddb.com/mods/q2psx-pc/news/q2psx-pc-050-play-quake-ii-for-the-playstation-natively-on-pc), as **News**, *Release everywhere*, platforms Windows, Mac and Linux, linked to the Q2PSX-PC profile. The published copy follows the text below with these changes: the title uses a colon instead of the dash, filenames and addresses are plain text because ModDB's editor turns inline code into block panels, the download list adds the ModDB files tab, and four gallery images sit between the sections. *Release everywhere* needs at least two images in the article.
**Article Thumbnail:** `.branding/promo/moddb/q2psx_moddb_news_thumb_1200x630.png`
**Summary (≤ 200 chars):** `Q2PSX-PC 0.5.0 brings native BFG10K & bump-list parity, ~2× faster CRT/bloom/STX/XA pipelines, launcher & gamepad polish, and Windows/Linux/macOS builds.`

```markdown
**Q2PSX-PC 0.5.0** is now available for **Windows x64, Linux x64, and macOS Apple silicon**.

Q2PSX-PC is an open-source (GPLv2) native PC recreation of **Hammerhead's 1999 PlayStation edition of Quake II**. Bring your own PAL (`SLES-01534`) or USA (`SLUS-00757`) disc or raw CUE/BIN image to experience the PlayStation campaign, movies, XA music, and 2–4 player local split-screen natively with mouse + keyboard or gamepads, expanded widescreen or classic `4:3`, and optional CRT & scene-only bloom.

### What's New in 0.5.0

#### Performance & Presentation (Pixel-for-Pixel Identical)
- **Faster software rendering with bloom active:** Unlocked the specialised 4-bit and SSE2 span/tile raster paths when bloom separation is on (verified across 28,000 fuzzed packets), alongside reciprocal divide tables, early clip rejection, cached per-node world vertices, static-model fast paths, and eliminated per-frame framebuffer copies.
- **2×–2.3× faster CRT & faster media decoding:** Hoisted loop invariants make CPU CRT roughly 2× faster, OpenGL uniform/FBO caching and `glTexSubImage2D` uploads make GPU CRT roughly 2.3× faster, STX movie decoding adds a 64-bit bitreader, Huffman LUTs and sparse-row IDCT, and CD-XA audio resampling is SSE2-vectorised.

#### Gameplay Parity
- **Native BFG10K behaviour:** Charging spawns the hidden `BFGBlast` entity with its charge rumble, cancels cleanly if you die before release, reveals the ball at the console's exact muzzle offset after frame 6, checks the hull, deducts 50 cells, plays `wep_bfg__f1y`, and applies the native pitch/roll view kick on the same tick.
- **Complete frame-swapped bump-list parity:** Bolts, BFG sweeps & beam searches, point hits, creature point collisions, and solid-box mover sweeps all read the console's per-frame actor list (`0x800B2B90..0x800B2B98`). Creature-fired BFG beams now damage the player in single-player, timed beams track stable body IDs across frame-list shifts, and blocked movers push, roll back, and deal 30 crush damage to every player and creature.

#### Launcher, Gamepad & Stability Polish
- **Smarter disc selector & gamepad handling:** Browsed and dropped disc images survive F5 refreshes and drive hot-plugs, missing 16px disc-font glyphs fall back cleanly for filenames with `_`, `[`, `]`, `+`, or `=`, minimising the launcher no longer exits with an error, and L2/R2 analog triggers apply hysteresis to prevent chatter.
- **Core library & client hardening:** Fixed bounds, overflow, NULL-guard, OpenGL error-drain, path normalisation, and Windows entry-point edge cases across the engine.

### Download & Join the Community
- **Download Q2PSX-PC 0.5.0:** https://github.com/themuffinator/Quake2-PSX-PC/releases/tag/v0.5.0
- **Source & Full Changelog:** https://github.com/themuffinator/Quake2-PSX-PC
- **DarkMatter Discord:** https://discord.gg/T32mFejwR4

*(Remember: no game data is included — supply your own PlayStation Quake II disc or raw CUE/BIN image.)*
```

### Patch article — `Q2PSX-PC 0.5.1`

A short note for a fix-only release; the launch article above stays the profile's main announcement.

**Article Title:** `Q2PSX-PC 0.5.1: Doors, Ladders and Revisits Fixed`
**Published:** [11 Dec 2026](https://www.moddb.com/mods/q2psx-pc/news/q2psx-pc-051-doors-ladders-and-revisits-fixed), as **News**, *Release everywhere*, platforms Windows, Mac and Linux, linked to the Q2PSX-PC profile, tagged like the launch article plus `Patch`. The published copy follows the text below in the launch article's HTML style, with the gallery images `02_q2psx_widescreen_atmosphere.png` and `05_q2psx_weapons_and_flares.png` after the intro and after the fixes, because *Release everywhere* needs two. The add form has no release choice: a new article saves as *Release when the date hits*, so open **Edit news**, choose *Release everywhere* and save again. That released it straight away; until then it showed as awaiting authorisation.
**Article Thumbnail:** `.branding/promo/moddb/q2psx_moddb_news_thumb_0.5.1_1200x630.png`, the launch thumbnail rebuilt with the 0.5.1 badge by `build_social_card_1200x630` in `scripts/build_promo_kit.py`. Rebuild it from the same `security_wide_clean` capture rather than rerunning the whole kit, which would overwrite the 0.5.0 assets already on ModDB.
**Summary (≤ 200 chars):** `Q2PSX-PC 0.5.1 is a small fix-up patch: opened double doors reveal the rooms behind them, ladders climb the right way, revisited maps keep their secrets, and uplinks centre in widescreen.`

```markdown
**Q2PSX-PC 0.5.1** is a small patch on top of 0.5.0 for **Windows x64, Linux x64 and macOS Apple silicon**. There are no new features: just four fixes found since the launch, each matched to the console's own code.

### What's Fixed

- **Double doors open properly.** Opening a double door now reveals the rooms behind it, the way the console does, instead of leaving them hidden. A save made with the door open restores it the same way.
- **Ladders and swimming follow your view again.** Looking up climbs and swims up; looking down goes down. Earlier builds had them reversed.
- **Going back keeps your progress.** Returning to an earlier map in the same unit (BASE2 to BASE3 and back, for example) keeps the secrets you found there and each area's kill count, including after loading a save.
- **Uplink screens are centred in widescreen.** The end-of-mission uplink sequences now sit in the middle of the widened frame.

### Download

- **Download Q2PSX-PC 0.5.1:** https://github.com/themuffinator/Quake2-PSX-PC/releases/tag/v0.5.1, or from the Files tab on this profile
- **Source & Full Changelog:** https://github.com/themuffinator/Quake2-PSX-PC
- **DarkMatter Discord:** https://discord.gg/T32mFejwR4

*(No game data is included: bring your own PlayStation Quake II disc or raw CUE/BIN image.)*
```

---

## 4. ModDB Media Upload Mapping

Upload these generated files from `.branding/promo/` into the corresponding ModDB slots:

The **Add Mod** form has three image slots. Use these files for them:

| ModDB form slot | ModDB's guidance | Local file under `.branding/promo/` | Dimensions |
| --- | --- | --- | --- |
| **Logo** (shown when browsing mods) | 1024×768 or larger, 8 MB max | `moddb/q2psx_moddb_logo_1440x1080.png` | `1440×1080` |
| **Icon** | 64×64 or larger, 1 MB max | `moddb/q2psx_moddb_icon_256.png` | `256×256` |
| **Header** (top of the profile; ModDB draws the title over its lower left) | 950×150, no text, 1 MB max | `moddb/q2psx_moddb_profile_header_950x150.png` | `950×150` |

The wide `940×370` banner and the `600×800` portrait cover do not fit a form slot. Use them as gallery images or inside the description:

| Use | Local file under `.branding/promo/` | Dimensions | Caption / Title on ModDB |
| --- | --- | --- | --- |
| **Feature banner** (gallery or description top) | `moddb/q2psx_moddb_header_940x370.png` *(or HiDPI `1920x756`)* | `940×370` / `1920×756` | Q2PSX-PC — Quake II for the PlayStation, Native on PC |
| **Portrait cover** (gallery) | `moddb/q2psx_moddb_boxart_600x800.png` | `600×800` | Q2PSX-PC Cover Art |
| **News Article Thumbnail** | `moddb/q2psx_moddb_news_thumb_1200x630.png` | `1200×630` | Q2PSX-PC 0.5.0 Release Banner |
| **Gallery 01 (Hero)** | `brand/q2psx_hero_1920x1080.png` | `1920×1080` | Q2PSX-PC 0.5.0 — Native PC recreation of Hammerhead's 1999 PS1 Quake II |
| **Gallery 02 (Widescreen)** | `framed/q2psx_framed_security_wide.png` | `1686×985` | SECURITY in auto-expanded widescreen — authentic 15-bit affine software rendering |
| **Gallery 03 (CRT + Bloom)** | `framed/q2psx_framed_crt_bloom_compare.png` | `1664×658` | Clean 15-bit software output vs. optional CRT emulation & scene-only GPU bloom (HUD unblurred) |
| **Gallery 04 (4:3 vs Wide)** | `framed/q2psx_framed_aspect_compare.png` | `1674×570` | Classic 4:3 console proportions vs. automatic widescreen FOV expansion |
| **Gallery 05 (4P Split-Screen)** | `framed/q2psx_framed_splitscreen_4p.png` | `1686×985` | 4-player local split-screen Deathmatch on MATRIX5 (mouse/KB + gamepads) |
| **Gallery 06 (Railgun FX)** | `framed/q2psx_framed_boss1_railgun.png` | `1686×985` | BOSS1 — electric railgun discharge verified against retail PAL & USA executables |
| **Gallery 07 (Native Flare)** | `framed/q2psx_framed_base1_flare.png` | `1686×985` | BASE1 — native PlayStation source-linked lens flare (optional bloom disabled) |
| **Gallery 08 (Violet Sky)** | `framed/q2psx_framed_matrix5_sky.png` | `1686×985` | MATRIX5 — signature PlayStation violet sky over rusted industrial walls |
| **Gallery 09 (Launcher & UI)** | `framed/q2psx_framed_launcher_and_title.png` | `1646×640` | Built-in disc selector launcher alongside the reconstructed PlayStation title menu |
| **Gallery 10 (Mission UI)** | `framed/q2psx_framed_mission_panel.png` | `1686×985` | BASE0 — original PlayStation mission computer briefing panel |

**Uploaded gallery.** The profile's gallery holds the six `1600×900` Reddit slides from `.branding/promo/reddit/`, not the framed set above. On 8 Dec 2026 each was titled with its slide's headline, described with its [`reddit.md`](reddit.md) caption and given a descriptive media URL. The upload's `01-q2psx-hero-launch` to `01-q2psx-hero-launch5` addresses now return 404, because ModDB does not redirect a renamed media URL:

| Media URL | File | Title |
| --- | --- | --- |
| [`q2psx-pc-050-launch-cover`](https://www.moddb.com/mods/q2psx-pc/images/q2psx-pc-050-launch-cover) | `01_q2psx_hero_launch.png` | Q2PSX-PC 0.5.0: Quake II for the PlayStation, native on modern PC |
| [`security-in-widescreen`](https://www.moddb.com/mods/q2psx-pc/images/security-in-widescreen) | `02_q2psx_widescreen_atmosphere.png` | Hammerhead's 1999 PlayStation edition, expanded to your window |
| [`software-crt-and-bloom-comparison`](https://www.moddb.com/mods/q2psx-pc/images/software-crt-and-bloom-comparison) | `03_q2psx_crt_bloom_compare.png` | Clean 15-bit software output or switchable CRT + scene-only bloom |
| [`four-player-split-screen`](https://www.moddb.com/mods/q2psx-pc/images/four-player-split-screen) | `04_q2psx_four_player_splitscreen.png` | PlayStation split-screen Deathmatch, Team Deathmatch & Versus |
| [`railgun-and-lens-flare`](https://www.moddb.com/mods/q2psx-pc/images/railgun-and-lens-flare) | `05_q2psx_weapons_and_flares.png` | Console-accurate weapons, native PS1 lens flares & tick-accurate demos |
| [`disc-selector-and-title-menu`](https://www.moddb.com/mods/q2psx-pc/images/disc-selector-and-title-menu) | `06_q2psx_launcher_and_title.png` | Built-in disc selector for PAL (SLES-01534) & USA (SLUS-00757) |

Uploading several images at once gave all six the first file's name, so after adding the framed set or any other images, set each one's name, summary and media URL through **Edit media** before linking to it anywhere.

*Tip:* ModDB also accepts raw unmodified captures if you prefer borderless full-screen lightbox shots — all 12 clean `0.5.0` captures are saved separately in `.branding/promo/captures/`.

## 5. Profile Theme (Custom CSS)

The profile wears a full-width theme built after the kit's 16:9 hero cover (`brand/q2psx_hero_1920x1080.png`). The profile header becomes a landing hero: the orange badge, the Q2PSX-PC wordmark, both straplines with the rule, a lead line and the three numbered points. SECURITY sits behind them in native pixels, feathered in from the right, and the profile tabs form the hero's bottom bar. The page fills the window from 1920 down to ModDB's 980 px minimum. Phones get a stacked single column instead.

**Applied 8 Dec 2026** (142,261 characters, checked against the stored copy after saving).

| Step | What to do |
| --- | --- |
| Source | [`moddb-theme.css`](moddb-theme.css) (tracked). Its header comment lists the design rules and every breakpoint. |
| Build | `python scripts/build_moddb_theme.py` generates the wordmark, strapline and points SVGs and the native SECURITY crop into `.branding/promo/moddb/theme/`. It inlines them and writes `.branding/promo/moddb/q2psx-moddb-theme.css`. That file embeds a game capture, so it stays gitignored. |
| Apply | Open **customize** on the profile, paste the whole built file into **Custom CSS** and click **Save profile**. Paste the built file, never the source. |
| Rules | ModDB rejects the whole field for any `<`, `>`, non-ASCII character, backslash or `@import`. It silently drops a save that names one of its advertising classes, even in a comment. The build refuses all of these. The theme never hides or restyles ModDB's ads. |

**Previewing an edit without saving.** A ModDB page cannot fetch from your machine, because Chrome's Local Network Access blocks a public page from reaching loopback. So the preview carries the CSS the other way:

1. Run `python scripts/build_moddb_theme.py --serve`.
2. Open `http://127.0.0.1:8765/?to=https://www.moddb.com/mods/q2psx-pc`. The page fetches the latest build and navigates to the profile with the CSS in the URL fragment, which the browser never sends to ModDB's server.
3. Run this line in the profile tab's console. It swaps any saved theme for the new one, in that tab only:

```js
document.querySelectorAll('style').forEach(e => e.textContent.length > 50000 && e.remove()); const s = document.createElement('style'); s.textContent = decodeURIComponent(location.hash.slice(13)); document.head.append(s); history.replaceState(null, '', location.pathname);
```

A profile in setup mode shows only the header, the summary and the setup steps; the description, the screenshot strip and the two columns appear after **Go Live**. To preview the theme on a page in that state, use any live mod page instead; the console line also removes that page's own theme.

## 6. Release Files

Each release goes on ModDB as one file per platform. The `v0.5.0` builds were added on 8 Dec 2026 and the `v0.5.1` builds on 11 Dec 2026; ModDB's MD5 for each matches the GitHub release archive:

| ModDB file | Archive | Platform |
| --- | --- | --- |
| [Q2PSX-PC 0.5.1 (Windows x64)](https://www.moddb.com/mods/q2psx-pc/downloads/q2psx-pc-051-windows-x64) | `q2psx-pc-0.5.1-windows-x64.zip` | Windows |
| [Q2PSX-PC 0.5.1 (Linux x64)](https://www.moddb.com/mods/q2psx-pc/downloads/q2psx-pc-051-linux-x64) | `q2psx-pc-0.5.1-linux-x64.tar.gz` | Linux |
| [Q2PSX-PC 0.5.1 (macOS Apple silicon)](https://www.moddb.com/mods/q2psx-pc/downloads/q2psx-pc-051-macos-apple-silicon) | `q2psx-pc-0.5.1-macos-arm64.tar.gz` | Mac |
| [Q2PSX-PC 0.5.0 (Windows x64)](https://www.moddb.com/mods/q2psx-pc/downloads/q2psx-pc-050-windows-x64) | `q2psx-pc-0.5.0-windows-x64.zip` | Windows |
| [Q2PSX-PC 0.5.0 (Linux x64)](https://www.moddb.com/mods/q2psx-pc/downloads/q2psx-pc-050-linux-x64) | `q2psx-pc-0.5.0-linux-x64.tar.gz` | Linux |
| [Q2PSX-PC 0.5.0 (macOS Apple silicon)](https://www.moddb.com/mods/q2psx-pc/downloads/q2psx-pc-050-macos-apple-silicon) | `q2psx-pc-0.5.0-macos-arm64.tar.gz` | Mac |

To add a release, open **Add file** on the profile once per archive:

- **Upload file:** click *upload a file from a URL*, paste the GitHub release asset URL (`https://github.com/themuffinator/Quake2-PSX-PC/releases/download/vX.Y.Z/<archive>`) and click **Upload from URL**. ModDB fetches the file itself, so nothing needs downloading first.
- **Preview image:** the profile logo from section 4, `.branding/promo/moddb/q2psx_moddb_logo_1440x1080.png`, saved as a 1440x1080 JPEG named `q2psx-pc-X.Y.Z-preview.jpg` (about 320 KB). This field has no URL mode, and ModDB's media host refuses cross-origin fetches, so the file has to come from disk. Without a file picker, serve a one-line page from `127.0.0.1` that navigates to the **Add file** form with the JPEG's base64 in the URL fragment; a page script can then put it in `localStorage` and on the field through a `DataTransfer`, for all three forms.
- **Schedule release:** choose **Release file immediately**. The form can default to a scheduled date.
- **Category** *Full Version*, the one matching **Platform**, and the name `Q2PSX-PC X.Y.Z (<platform>)`.
- **Summary:** text only, 50 to 1000 characters: what the build is, that it needs your own disc, and how to start it.
- **Description:** the install steps from the GitHub release notes, a few highlights, and the archive's SHA-256. ModDB's editor turns inline code into block panels, so set filenames in bold.
