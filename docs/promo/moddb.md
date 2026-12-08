# ModDB Promo Pack — Q2PSX-PC

Complete setup copy for creating the **Q2PSX-PC** ModDB profile, uploading curated artwork/screenshots, and publishing the `v0.4.0` launch news article.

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

### Key Features (`v0.4.0`)

- **Native PC & Modern Display Support:** Runs in a resizable window with `--aspect auto` expanded widescreen FOV, or traditional `--aspect 4:3` console proportions.
- **Authentic PlayStation Visuals + Optional Enhancements:** The software GPU deliberately retains affine texture mapping, ordered dithering, 15-bit RGB555 colour, and native PS1 lens flares. Optional **CRT emulation** (scanlines, phosphor grille, curvature) and **scene-only GPU bloom** (keeps HUD text sharp) are switchable under **OPTIONS → VIDEO OPTIONS** and off by default.
- **Full Campaign, Movies & Soundtrack:** Plays the single-player campaign, mission computer orders, `.STX` intro/outro films, XA music tracks, and 44.1 kHz SPU sound effects (Gaussian filtering + ADSR envelopes).
- **2–4 Player Local Split-Screen:** Deathmatch, Team Deathmatch, and Versus on one computer. Keyboard + mouse control player one with gamepads on players two through four (or `--gamepad-player-one` for all pads), complete with per-player controller profiles and pause ownership. *(Local only — network play is not available.)*
- **Mouse, Keyboard & DualShock Rumble:** Full WASD + mouse look, wheel weapon switching, quick-save/quick-load (`F9`/`F10`), automatic gamepad detection, and the console's own 16 DualShock vibration patterns.
- **Built-In Disc Selector:** Open `q2psx.exe` (or drag-and-drop a `.cue` onto it on Windows) to choose a disc image or optical CD drive. Remembers your last disc and explains clearly if a track file is missing or an unsupported disc is selected.
- **Disassembly-Driven Fidelity:** All six retail attract demos (three PAL, three USA) replay tick-for-tick against the discs' own code, with console-accurate weapon muzzle points, aim pitch, actor bump lists, zone-gate persistence, and grenade behaviour.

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

## 3. Launch News Article — `Q2PSX-PC 0.4.0 Released`

**Article Title:** `Q2PSX-PC 0.4.0 — Play Quake II for the PlayStation Natively on PC`
**Article Thumbnail:** `.branding/promo/moddb/q2psx_moddb_news_thumb_1200x630.png`
**Summary (≤ 200 chars):** `Q2PSX-PC 0.4.0 brings faster software rendering and loads, console-exact aiming and zone persistence, split-screen refinements, and Windows/Linux/macOS releases.`

```markdown
**Q2PSX-PC 0.4.0** is now available for **Windows x64, Linux x64, and macOS Apple silicon**.

Q2PSX-PC is an open-source (GPLv2) native PC recreation of **Hammerhead's 1999 PlayStation edition of Quake II**. Bring your own PAL (`SLES-01534`) or USA (`SLUS-00757`) disc or raw CUE/BIN image to experience the PlayStation campaign, movies, XA music, and 2–4 player local split-screen natively with mouse + keyboard or gamepads, expanded widescreen or classic `4:3`, and optional CRT & scene-only bloom.

### What's New in 0.4.0

#### Performance & Usability
- **Roughly 2× faster software rendering, pixel-for-pixel identical:** Two optimisation passes (per-triangle state decode, row-based VRAM addressing, and SSE2 fast paths for 4-bit dithered textured spans) cut gameplay CPU cost dramatically while staying byte-identical across test frames and fuzzed packet streams.
- **Levels load in about half the CPU time** through multi-sector disc reads and cached executable digests.
- **Clearer disc & CLI diagnostics:** Missing `.bin` tracks are named explicitly, unsupported archives/formats or PC `baseq2` folders explain what went wrong, and dropping a `.cue` onto `q2psx.exe` launches it directly.

#### Gameplay & Presentation Parity
- **Shots go where you aim when looking up or down:** Fixed pitch sign alignment between camera, view weapon, and console fire matrices, matching the console's default stick inversion rules too.
- **Disassembly-verified weapons & combat:** Every shot leaves from the console's exact muzzle point (verified against both PAL and USA discs), bodies block and stop shots using the console's previous-frame slot-order actor list, and hand grenades follow `Grenade3`'s exact fuse, throw, rumble, and sound timing.
- **Console-accurate zone gates:** Creatures left alive in another zone return freshly spawned from the console's compact respawn record, bodies return on their death clip's final frame, and gibs/dropped pickups stay behind.
- **Visual details restored:** Fading items and bodies draw as additive see-through ghosts, shattered panes and crates scatter textured tumbling shards, and teleporters run the console's 4-frame weapon fade.
- **Split-screen polish:** Pause menus belong strictly to the player who paused, disconnected pads are tracked individually, death-cam roll runs at the console's rate in every pane, and player one's controller style survives switching to keyboard.
- **Sanitizer-clean & tick-accurate demos:** All six retail attract demos replay tick-for-tick against the console's code, and the full suite + disc sweep pass MSVC ASan, GCC/Clang ASan+UBSan, and Clang MSan cleanly.

### Download & Join the Community
- **Download Q2PSX-PC 0.4.0:** https://github.com/themuffinator/Quake2-PSX-PC/releases/tag/v0.4.0
- **Source & Full Changelog:** https://github.com/themuffinator/Quake2-PSX-PC
- **DarkMatter Discord:** https://discord.gg/T32mFejwR4

*(Remember: no game data is included — supply your own PlayStation Quake II disc or raw CUE/BIN image. Saves from 0.3.0 still load in 0.4.0.)*
```

---

## 4. ModDB Media Upload Mapping

Upload these generated files from `.branding/promo/` into the corresponding ModDB slots:

| ModDB Slot | Local file under `.branding/promo/` | Dimensions | Caption / Title on ModDB |
| --- | --- | --- | --- |
| **Profile Header** | `moddb/q2psx_moddb_header_940x370.png` *(or HiDPI `1920x756`)* | `940×370` / `1920×756` | Q2PSX-PC — Quake II for the PlayStation, Native on PC |
| **Profile Boxart / Cover** | `moddb/q2psx_moddb_boxart_600x800.png` | `600×800` | Q2PSX-PC Cover Art |
| **Profile Avatar / Icon** | `brand/q2psx_avatar_square.png` | `1080×1080` | Q2PSX-PC Project Emblem |
| **News Article Thumbnail** | `moddb/q2psx_moddb_news_thumb_1200x630.png` | `1200×630` | Q2PSX-PC 0.4.0 Release Banner |
| **Gallery 01 (Hero)** | `brand/q2psx_hero_1920x1080.png` | `1920×1080` | Q2PSX-PC 0.4.0 — Native PC recreation of Hammerhead's 1999 PS1 Quake II |
| **Gallery 02 (Widescreen)** | `framed/q2psx_framed_security_wide.png` | `1686×985` | SECURITY in auto-expanded widescreen — authentic 15-bit affine software rendering |
| **Gallery 03 (CRT + Bloom)** | `framed/q2psx_framed_crt_bloom_compare.png` | `1664×658` | Clean 15-bit software output vs. optional CRT emulation & scene-only GPU bloom (HUD unblurred) |
| **Gallery 04 (4:3 vs Wide)** | `framed/q2psx_framed_aspect_compare.png` | `1674×570` | Classic 4:3 console proportions vs. automatic widescreen FOV expansion |
| **Gallery 05 (4P Split-Screen)** | `framed/q2psx_framed_splitscreen_4p.png` | `1686×985` | 4-player local split-screen Deathmatch on MATRIX5 (mouse/KB + gamepads) |
| **Gallery 06 (Railgun FX)** | `framed/q2psx_framed_boss1_railgun.png` | `1686×985` | BOSS1 — electric railgun discharge verified against retail PAL & USA executables |
| **Gallery 07 (Native Flare)** | `framed/q2psx_framed_base1_flare.png` | `1686×985` | BASE1 — native PlayStation source-linked lens flare (optional bloom disabled) |
| **Gallery 08 (Violet Sky)** | `framed/q2psx_framed_matrix5_sky.png` | `1686×985` | MATRIX5 — signature PlayStation violet sky over rusted industrial walls |
| **Gallery 09 (Launcher & UI)** | `framed/q2psx_framed_launcher_and_title.png` | `1646×640` | Built-in disc selector launcher alongside the reconstructed PlayStation title menu |
| **Gallery 10 (Mission UI)** | `framed/q2psx_framed_mission_panel.png` | `1686×985` | BASE0 — original PlayStation mission computer briefing panel |

*Tip:* ModDB also accepts raw unmodified captures if you prefer borderless full-screen lightbox shots — all 12 clean `0.4.0` captures are saved separately in `.branding/promo/captures/`.
