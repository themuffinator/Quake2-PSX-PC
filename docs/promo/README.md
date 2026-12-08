# Q2PSX-PC Promotional Kit

Curated launch and `v0.5.0` promotional package for **Reddit**, **Discord**, and **ModDB**, structured around the openQ4 community release style and grounded in [`docs/DESIGN.md`](../DESIGN.md) and [`docs/releases/0.5.0.md`](../releases/0.5.0.md).

## What is in this kit

| File | Purpose |
| --- | --- |
| [`reddit.md`](reddit.md) | Ready-to-post submissions for `r/quake`, `r/boomershooters`, `r/psx`, and `r/pcgaming` / `r/retrogaming`, plus the 6-slide gallery order and slide captions. |
| [`discord.md`](discord.md) | DarkMatter Discord launch announcement, external retro/Quake server showcase snippets, and attachment recommendations. |
| [`discord-release-embed.json`](discord-release-embed.json) | Ready-to-send Discord webhook embed payload modeled on openQ4's automated release announcements. |
| [`moddb.md`](moddb.md) | Full ModDB profile metadata, page description, launch news article for `v0.5.0`, media upload mapping, and the profile theme. |
| [`moddb-theme.css`](moddb-theme.css) | Source of the full-width ModDB profile theme with the hero landing. Build the paste-ready copy with [`../../scripts/build_moddb_theme.py`](../../scripts/build_moddb_theme.py). |
| [`../../scripts/build_promo_kit.py`](../../scripts/build_promo_kit.py) | Reproducible capture + composition script that builds all local visual assets into `.branding/promo/`. |

## Visual assets (local, gitignored)

Per [`scripts/check_paths.py`](../../scripts/check_paths.py), no rendered frames or artwork are tracked in Git. All visual assets are generated locally in `.branding/promo/` from deterministic `--headless` captures of the staged `0.5.0` client (`.install/q2psx.exe`) using your disc (`.install/disc/game.cue`).

To regenerate the entire visual kit from scratch (fresh headless captures + all composed graphics):

```powershell
python scripts/build_promo_kit.py --capture
```

To re-compose graphics after tweaking layouts while reusing existing captures:

```powershell
python scripts/build_promo_kit.py
```

Review every generated file at a glance in `.branding/promo/q2psx_promo_contact_sheet.png`, and check full capture provenance (commit, disc serial, exact CLI flags, dimensions, SHA-256) in `.branding/promo/promo-manifest.json`.

### Asset catalog by destination

| Local file under `.branding/promo/` | Dimensions | Best used for |
| --- | --- | --- |
| `brand/q2psx_banner_transparent.png` | `1200×360` (RGBA) | Transparent project header banner (ModDB description top, forum signatures, future web/README use). Works on light and dark backgrounds. |
| `brand/q2psx_avatar_square.png` | `1080×1080` | ModDB profile avatar/icon, Discord webhook avatar, social profile picture. |
| `brand/q2psx_hero_1920x1080.png` | `1920×1080` | Full-HD hero key art, press/video cover, high-res banner fallback. |
| `brand/q2psx_social_card_1200x630.png` | `1200×630` | OpenGraph / link preview card, Discord embed image, ModDB news thumbnail. |
| `moddb/q2psx_moddb_logo_1440x1080.png` | `1440×1080` | ModDB **Logo** slot (4:3 listing image, no version number). |
| `moddb/q2psx_moddb_icon_256.png` | `256×256` | ModDB **Icon** slot. |
| `moddb/q2psx_moddb_profile_header_950x150.png` | `950×150` | ModDB **Header** slot (text-free; ModDB overlays the title). |
| `moddb/q2psx_moddb_header_940x370.png` | `940×370` | Wide feature banner for the ModDB gallery or description top. |
| `moddb/q2psx_moddb_header_1920x756.png` | `1920×756` | Wide feature banner (2× HiDPI master). |
| `moddb/q2psx_moddb_boxart_600x800.png` | `600×800` | Portrait cover for the ModDB gallery. |
| `moddb/q2psx_moddb_news_thumb_1200x630.png` | `1200×630` | ModDB launch news article preview image. |
| `reddit/01_q2psx_hero_launch.png` .. `06_q2psx_launcher_and_title.png` | `1600×900` (all 6) | Uniform 16:9 Reddit gallery deck (zero aspect jumps or letterboxing between slides). |
| `discord/q2psx_discord_embed_card.png` | `1200×630` | Discord release announcement embed card. |
| `discord/q2psx_discord_4shot_mosaic.png` | `1600×900` | Single-image 2×2 showcase for Discord servers where one crisp attachment beats a multi-image flood. |
| `framed/q2psx_framed_security_wide.png` | `1686×985` (RGBA) | OpenQ4-style instrument-plate framed `SECURITY` widescreen gameplay. |
| `framed/q2psx_framed_boss1_railgun.png` | `1686×985` (RGBA) | Framed `BOSS1` electric railgun discharge. |
| `framed/q2psx_framed_splitscreen_4p.png` | `1686×985` (RGBA) | Framed 4-player local split-screen (`MATRIX5`). |
| `framed/q2psx_framed_base1_flare.png` | `1686×985` (RGBA) | Framed `BASE1` native source-linked PlayStation lens flare. |
| `framed/q2psx_framed_matrix5_sky.png` | `1686×985` (RGBA) | Framed `MATRIX5` violet PlayStation sky & warm rock. |
| `framed/q2psx_framed_mission_panel.png` | `1686×985` (RGBA) | Framed `BASE0` PlayStation mission computer overlay. |
| `framed/q2psx_framed_crt_bloom_compare.png` | `1664×658` (RGBA) | Exact-aspect side-by-side: `CLEAN 15-BIT SOFTWARE` vs `OPTIONAL CRT + SCENE BLOOM`. |
| `framed/q2psx_framed_aspect_compare.png` | `1674×570` (RGBA) | Exact-aspect side-by-side: `CLASSIC 4:3 CONSOLE` vs `AUTO WIDESCREEN FOV`. |
| `framed/q2psx_framed_launcher_and_title.png` | `1646×640` (RGBA) | Framed built-in disc selector beside the reconstructed PlayStation title screen. |
| `captures/*.png` | `1600×899`, `1200×900`, `960×600` | Unmodified deterministic `0.5.0` engine captures for ModDB raw gallery uploads or press requests. |

## Core links used across the campaign

- **GitHub Repository:** `https://github.com/themuffinator/Quake2-PSX-PC`
- **Downloads (v0.5.0 / Latest):** `https://github.com/themuffinator/Quake2-PSX-PC/releases/latest`
- **v0.5.0 Release Notes:** `https://github.com/themuffinator/Quake2-PSX-PC/releases/tag/v0.5.0`
- **Issue Tracker:** `https://github.com/themuffinator/Quake2-PSX-PC/issues`
- **DarkMatter Discord:** `https://discord.gg/T32mFejwR4`
- **ModDB Page:** `https://www.moddb.com/mods/q2psx-pc` *(created and taken live 8 Dec 2026, with the full-width theme from `moddb.md` section 5, the three `v0.5.0` builds from section 6 and the section 3 launch article. Add the link to the Reddit and Discord posts.)*

## Recommended rollout order

1. **Publish the ModDB profile & `v0.5.0` launch article first.** ModDB moderation takes time to approve a new page; once live, you can include the ModDB mirror link alongside GitHub in Reddit and Discord posts.
2. **Announce in the DarkMatter Discord** (`discord.md` + `discord-release-embed.json`) so existing openQ4 / DarkMatter players can test, share impressions, and seed early feedback.
3. **Post on `r/quake` first**, using the 6-slide image gallery (`reddit/01_*.png` .. `06_*.png`) plus the prepared top-level comment immediately after posting.
4. **Follow up 12–24 hours later on `r/boomershooters` and `r/psx`** (tailored titles and angles in `reddit.md` — avoid copy-pasting identical text across subreddits so posts feel native to each community).
5. **Share in external retro / PlayStation / source-port Discords** using the compact showcase snippet and `discord/q2psx_discord_4shot_mosaic.png`.

## Editorial guardrails (from `docs/DESIGN.md` §16)

- Always state clearly that **no game data is included** — players must supply their own legally obtained PlayStation disc or CUE/BIN image (`SLES-01534` PAL or `SLUS-00757` USA).
- Keep the project's identity explicit: **a native PC recreation of Hammerhead's 1999 PlayStation edition of Quake II**, not affiliated with or endorsed by id Software, Hammerhead, Activision, or Sony.
- Do not claim complete hardware bit-exactness or online multiplayer; keep the honest `1.0` boundary and local-only split-screen scope upfront (just like openQ4's Known Limitations sections).
- Never retouch raw gameplay pixels or present CRT/bloom shots without labelling them as optional presentation modes.
