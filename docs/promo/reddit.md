# Reddit Promo Pack — Q2PSX-PC (`v0.5.0` Launch)

Modeled on openQ4's high-engagement `r/quake` and `r/boomershooters` milestone posts: lead visually with a clean, uniform 16:9 image gallery, put download links and clear honest details in the immediate top-level OP comment (or body text on text-enabled galleries), and adapt the angle to what each subreddit cares about most.

---

## Visual Gallery Deck (Upload in Exact Order)

All six slides under `.branding/promo/reddit/` are rendered at exact `1600×900` (16:9) so Reddit's gallery viewer never jumps or crops awkwardly between slides.

| Slide | Local file (`.branding/promo/reddit/`) | Short Reddit slide caption (≤ 180 chars) |
| --- | --- | --- |
| 1 | `01_q2psx_hero_launch.png` | Q2PSX-PC 0.5.0 — native PC recreation of Hammerhead's 1999 PlayStation Quake II (Windows, Linux, macOS, GPLv2). |
| 2 | `02_q2psx_widescreen_atmosphere.png` | SECURITY in auto-expanded widescreen: authentic 15-bit RGB555 affine software rendering with fitted HUD. |
| 3 | `03_q2psx_crt_bloom_compare.png` | Clean 15-bit software output vs. optional GPU CRT emulation & scene-only bloom (both off by default; HUD stays sharp). |
| 4 | `04_q2psx_four_player_splitscreen.png` | Local 2–4 player split-screen Deathmatch, Team Deathmatch & Versus on MATRIX5 (mouse/keyboard + gamepads). |
| 5 | `05_q2psx_weapons_and_flares.png` | Disassembly-verified weapons & native PS1 source-linked lens flares (BOSS1 railgun & BASE1). |
| 6 | `06_q2psx_launcher_and_title.png` | Built-in disc selector & classic PS1 front end — point it at your own PAL (SLES-01534) or USA (SLUS-00757) CUE/BIN or CD. |

---

## 1. Primary Post — `r/quake`

**Format:** Image Gallery (`01`–`06` above) + paste the OP comment immediately after submitting (or include the shortened body directly in Reddit's gallery post body if preferred).

### Title options (pick one)

- **Recommended:** `Q2PSX-PC 0.5.0 — Play Hammerhead's 1999 PlayStation Quake II natively on PC (widescreen, 4P split-screen, optional CRT/bloom, Windows/Linux/macOS)`
- **Shorter punchy:** `Q2PSX-PC 0.5.0 is out: a native PC recreation of Quake II for the PlayStation (bring your own disc)`

### Body / Immediate Top-Level OP Comment

```markdown
Hey r/quake — I'm the developer behind **openQ4**, and I've also been building **Q2PSX-PC**: an open-source, native PC recreation of **Hammerhead's 1999 PlayStation edition of Quake II**, written in C11 + SDL3.

For anyone who never played the PS1 release (or remembers it fondly), Hammerhead's Quake II isn't just a shrunk-down PC port — it has its own multi-zone level layouts, distinct blue/violet lighting and source-linked lens flares, different encounter pacing, its own front end, and 4-player split-screen multiplayer.

**v0.5.0** is out now for **Windows x64, Linux x64, and macOS Apple silicon**.

### What works right now
- **Full campaign & presentation:** Single-player campaign, mission computer orders, unit-end uplink sequences, STX movies, XA music, 44.1 kHz SPU audio (Gaussian filter + ADSR), and quick-save/load.
- **2–4 player local split-screen:** Deathmatch, Team Deathmatch, and Versus on one PC (keyboard + mouse for player 1, gamepads for players 2–4, or `--gamepad-player-one` for all pads).
- **Widescreen & optional display effects:** Window expands FOV automatically (or `--aspect 4:3` for classic proportions). Includes optional **CRT emulation** and **scene-only GPU bloom** (both off by default; HUD stays sharp). The software renderer deliberately keeps PS1 affine texture mapping and 15-bit RGB555 colour.
- **Modern controls + DualShock rumble:** Native WASD + mouse look, automatic controller support, and the console's own DualShock vibration patterns (shots, hits, explosions, Tank Commander footsteps).
- **Built-in disc selector:** Launch `q2psx` (or drop a `.cue` onto `q2psx.exe` on Windows) and pick your disc image or optical drive.

### Highlights in v0.5.0
- **Native BFG10K & full bump-list parity:** The BFG10K now charges, cancels on death, launches from the console's exact muzzle offset, spends cells, and applies the native pitch/roll view kick on the console's tick. Every remaining actor collision, projectile sweep, BFG beam search, and blocked mover (including crush damage across all players & creatures) now uses the console's frame-swapped bump list.
- **Much faster rendering, CRT, bloom, video & audio — pixel-for-pixel identical:** Unlocked the SSE2 & specialised 4-bit software rasteriser paths when bloom separation is active, cut GPU CRT cost by ~2.3× and CPU CRT by ~2×, vectorised CD-XA audio resampling with SSE2, and sped up STX movie decoding and model/world draws.
- **Launcher & gamepad polish:** Browsed/dropped discs survive F5 refreshes and drive hot-plugs, missing 16px disc-font glyphs fall back cleanly for special characters in filenames, minimising the launcher no longer exits with an error, and L2/R2 analog triggers use hysteresis to stop chatter.
- **Hardened core & tick-accurate attract demos:** All 6 retail attract demos (3 PAL, 3 USA) replay tick-for-tick against the discs' own code, backed by bounds/overflow/UB fixes across the core libraries and OpenGL/Windows entry paths.

### Requirements & honest caveats
- **No game data is included.** You need your own PlayStation Quake II disc or raw **CUE + BIN** image (`SLES-01534` Europe or `SLUS-00757` USA; raw 2352-byte images preserve XA music and films). PC and N64 versions are not supported.
- **Work in progress toward 1.0:** Local split-screen only (no online/LAN multiplayer). Hardware-only measurements (retail PS1 GPU timing, final audio levels, movie A/V phase, physical DualShock verification) remain on the post-1.0 list.

### Links
- **Download v0.5.0:** https://github.com/themuffinator/Quake2-PSX-PC/releases/tag/v0.5.0
- **GitHub & Source (GPLv2):** https://github.com/themuffinator/Quake2-PSX-PC
- **Discord (DarkMatter community):** https://discord.gg/T32mFejwR4
- **Bug reports & feedback:** https://github.com/themuffinator/Quake2-PSX-PC/issues

Every release archive includes an offline `USER-GUIDE.html` with controls, launch options, and troubleshooting. Would love feedback from anyone who takes it for a spin on their PAL or USA disc!
```

---

## 2. Subreddit Variant — `r/boomershooters`

**Angle:** Focus on why Hammerhead's 1999 PS1 Quake II is a genuinely distinct retro FPS worth playing today — bespoke maps, moody blue/violet lighting, crunchy 15-bit affine charm, 4-player couch split-screen, and silky mouse + WASD without fighting an emulator.

### Title

`Q2PSX-PC 0.5.0 — Play Hammerhead's 1999 PlayStation version of Quake II natively on PC with mouse + WASD, widescreen, 4P split-screen & optional CRT/bloom`

### Body / Top-Level OP Comment

```markdown
If you've replayed PC Quake II a dozen times (or loved the remaster) and never tried Hammerhead's **1999 PlayStation edition**, it's a surprisingly different beast: reworked multi-zone maps, heavy cobalt/violet lighting with native PS1 lens flares, punchy pacing, and a killer 4-player split-screen mode.

**Q2PSX-PC** is an open-source native PC recreation (C11 + SDL3, GPLv2) that reads your own PS1 disc/image and runs the recreated game natively on **Windows, Linux, and macOS** — no emulator input hacks required.

### Why give it a try
- **Native mouse + WASD (and gamepads):** Smooth mouse look, wheel weapon switching, quick-save/load (`F9`/`F10`), and real DualShock rumble patterns on controllers.
- **Authentic PS1 look, modern display comfort:** Keeps the crunchy 15-bit RGB555 affine software renderer (no perspective-correct cheat), expands smoothly to widescreen (`--aspect auto`) or stays `4:3`, and adds optional **CRT emulation + scene-only bloom** (both off by default, HUD stays crisp).
- **Full campaign + 4-player local split-screen:** Campaign, movies, XA music, mission briefings, plus 2–4 player Deathmatch, Team Deathmatch, and Versus on one screen.
- **New in v0.5.0:** Console-accurate BFG10K charge/fire/kick and full frame-swapped bump-list collision parity, ~2× faster CPU CRT and ~2.3× faster GPU CRT + bloom-split SSE2 rasterisation, faster STX video and SSE2 XA audio, plus launcher and analog-trigger reliability fixes.

### What you need
- Your own PS1 **Quake II** disc or raw **CUE + BIN** dump (`SLES-01534` PAL or `SLUS-00757` USA). **No game files are included** (PC and N64 versions don't work).
- Local split-screen only (no online multiplayer).

**Download v0.5.0:** https://github.com/themuffinator/Quake2-PSX-PC/releases/tag/v0.5.0
**Source (GPLv2):** https://github.com/themuffinator/Quake2-PSX-PC
**Community Discord:** https://discord.gg/T32mFejwR4
```

---

## 3. Subreddit Variant — `r/psx`

**Angle:** PlayStation preservation and engineering craft — reverse-engineered from PAL (`SLES-01534`) and USA (`SLUS-00757`) discs, authentic RGB555 affine rendering, 44.1 kHz SPU Gaussian audio + XA streaming, DualShock vibration envelopes, and tick-for-tick retail attract demo lockstep.

### Title

`Q2PSX-PC 0.5.0 — Native PC recreation of Hammerhead's 1999 PS1 Quake II (SLES-01534 & SLUS-00757), with 15-bit affine renderer, 4P split-screen & DualShock rumble`

### Body / Top-Level OP Comment

```markdown
Quake II on the PS1 (Hammerhead, 1999) was one of the most impressive technical achievements on the console — custom multi-zone engine, dynamic coloured lighting, lens flares, and 4-player multitap split-screen.

I've been working on **Q2PSX-PC**, an open-source native PC recreation (C11 + SDL3, GPLv2) built from studying both the **Europe (`SLES-01534`)** and **USA (`SLUS-00757`)** PlayStation discs. Rather than emulating the MIPS CPU, it reads your own PS1 disc or raw CUE/BIN image and executes the recreated game logic, software GPU/GTE pipeline, and audio natively on Windows, Linux, and macOS.

### Preservation & accuracy focus
- **Authentic PS1 rendering character:** Software GPU retains affine texture mapping, 15-bit RGB555 output, ordered dithering, native source-linked lens flares, 16-shadow frame cap, and additive ghost fades. Supports classic `4:3` or auto-expanded widescreen plus optional CRT & scene-only bloom (off by default).
- **Audio & FMV straight from raw Mode 2 sectors:** 44.1 kHz SPU voice decoding with Gaussian filtering and ADSR envelopes, XA music interpolation, and `.STX` intro/outro movies.
- **Disassembly-verified gameplay (v0.5.0):** All 6 retail attract demos (3 PAL, 3 USA) replay tick-for-tick against the disc's own code. v0.5.0 completes native BFG10K charge/release/view-kick behaviour and moves every remaining projectile/actor/mover collision query onto the console's frame-swapped bump list, alongside bit-identical SIMD/GPU CRT/STX/XA speedups.
- **Full 2–4 player local split-screen & DualShock patterns:** Transcribes all 16 `ShockData` vibration envelopes (weapons, hits, explosions, Tank Commander footsteps) to modern gamepads, alongside native mouse/keyboard support and L2/R2 trigger hysteresis.

### Honest limitations
- Still pre-1.0: measurements requiring capture off real retail PS1 hardware (GPU scanout timing, final audio levels, movie A/V phase, physical DualShock comparison) are tracked separately as post-1.0 qualification.
- **No game assets included** — bring your own PAL or USA disc (raw 2352-byte CUE+BIN recommended for XA music and movies; physical CD drives also supported on Windows/Linux).

**Download v0.5.0:** https://github.com/themuffinator/Quake2-PSX-PC/releases/tag/v0.5.0
**GitHub (GPLv2):** https://github.com/themuffinator/Quake2-PSX-PC
**Discord (DarkMatter):** https://discord.gg/T32mFejwR4
```

---

## 4. Short Discovery Variant — `r/pcgaming` or `r/retrogaming`

**Format:** Image Gallery (`01`–`06`) + concise comment.

### Title

`Q2PSX-PC 0.5.0 — Play Hammerhead's 1999 PlayStation edition of Quake II natively on PC (widescreen, mouse/KB, 4-player split-screen, optional CRT & bloom)`

### Comment

```markdown
**Q2PSX-PC** is an open-source (GPLv2) native PC recreation of Hammerhead's 1999 PlayStation version of Quake II — built in C11 + SDL3 for **Windows, Linux, and macOS**.

Point it at your own PS1 disc or CUE/BIN image (`SLES-01534` Europe or `SLUS-00757` USA — no game data is included) to play the full PS1 campaign, movies, XA soundtrack, and 2–4 player local split-screen natively with mouse + WASD or gamepads, widescreen or `4:3`, and optional CRT emulation & scene-only bloom.

- **Download v0.5.0:** https://github.com/themuffinator/Quake2-PSX-PC/releases/tag/v0.5.0
- **Source & docs:** https://github.com/themuffinator/Quake2-PSX-PC
- **Discord:** https://discord.gg/T32mFejwR4
```

---

## Reddit Posting Checklist

- Post as an **Image & Video Gallery** with all 6 `1600×900` slides from `.branding/promo/reddit/` — Slide 1 (`01_q2psx_hero_launch.png`) acts as the feed thumbnail.
- Post the OP comment within 60 seconds so links and disc requirements are immediately visible.
- Wait 12–24 hours between subreddits and respond to early comments (especially questions about how PS1 Quake II differs from PC/N64 Quake II and which disc formats work).
- Check each subreddit's self-promotion/flair rules before posting (e.g., `Release` / `Source Port` / `Mod` / `Showoff` flair where required).
