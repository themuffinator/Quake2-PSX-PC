#!/usr/bin/env python3
"""Build the Q2PSX-PC ModDB profile theme from docs/promo/moddb-theme.css.

The source stylesheet is tracked; everything it inlines is generated here
into the gitignored .branding/promo/moddb/theme/ directory, and the
paste-ready stylesheet is written beside it as
.branding/promo/moddb/q2psx-moddb-theme.css. That output carries a
base64 copy of a game capture, so it never goes into Git.

Generated assets:
  hero-wordmark.svg  "Q2PSX-PC" outlined from the reconstructed Q2PSX Menu
                     face, with the hero's dark drop shadow.
  hero-strap.svg     The two Q2PSX Advert straplines and the blue rule with
                     its orange lead, as on the 16:9 hero cover.
  hero-points.svg    The hero's three numbered feature lines (Consolas
                     numbers, Arial Bold text; textLength pins the width so a
                     substitute face cannot overflow).
  hero-scene.webp    SECURITY at the renderer's native resolution, HUD and
                     left quarter cropped, lossless. The page scales it up
                     with image-rendering: pixelated.

ModDB's profile CSS field rejects the whole save for any less-than or
greater-than character, any non-ASCII character, any backslash and
@import, and silently drops a save that names one of its advertising
classes. This build strips comments, inlines url(inline:NAME), and refuses
all of those, so the output can be pasted as it is.

Usage:
    python scripts/build_moddb_theme.py           build only
    python scripts/build_moddb_theme.py --serve   build, then serve a preview relay

A ModDB page cannot fetch from this machine (Chrome's Local Network Access
blocks a public page reaching loopback), so --serve carries the CSS the
other way: http://127.0.0.1:8765/?to=<ModDB URL> fetches the latest build
and navigates to that URL with the CSS in the fragment, which the browser
never sends to ModDB's server. docs/promo/moddb.md has the console line
that applies it there.
"""
from __future__ import annotations

import base64
import html
import http.server
import json
import re
import sys
from pathlib import Path

import numpy as np
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from PIL import Image, ImageFont

ROOT = Path(__file__).resolve().parents[1]
TOKENS_PATH = ROOT / "docs" / "design" / "tokens.json"
FONTS_DIR = ROOT / ".branding" / "fonts"
CAPTURE = ROOT / ".branding" / "promo" / "captures" / "security_wide_clean.png"
SRC_CSS = ROOT / "docs" / "promo" / "moddb-theme.css"
ASSET_DIR = ROOT / ".branding" / "promo" / "moddb" / "theme"
OUT_CSS = ROOT / ".branding" / "promo" / "moddb" / "q2psx-moddb-theme.css"

# Learned on openQ4's page (2026-11-27): naming any of these, even in a
# comment, makes ModDB drop the save without a message. They are also the
# advertising containers a profile style must never touch.
MODDB_AD_CLASSES = ("headermediabox", "footermediabox", "nextmediabox", "supporter", "adsbygoogle")
INLINE_TYPES = {".svg": "image/svg+xml", ".png": "image/png", ".webp": "image/webp"}
INLINE_RE = re.compile(r"url\(inline:([^)\s]+)\)")

# The hero's feature lines, as drawn by build_promo_kit.build_hero_16x9.
POINTS = [
    ("01", "Widescreen auto-FOV & optional CRT + scene bloom"),
    ("02", "Full campaign, movies, XA audio & 4-player split-screen"),
    ("03", "Mouse + keyboard, gamepads & DualShock rumble"),
]


class BuildError(Exception):
    pass


def palette() -> dict[str, str]:
    data = json.loads(TOKENS_PATH.read_text(encoding="utf-8"))
    return {k: v["value"] for k, v in data["colors"].items()}


def num(v: float) -> str:
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


def outline_run(font: TTFont, text: str, size: float, x: float, baseline: float, tracking: float = 0.0):
    """Outline one line of text; return (path data, right edge, (ymin, ymax))."""
    glyphs = font.getGlyphSet()
    cmap = font.getBestCmap()
    scale = size / font["head"].unitsPerEm
    parts: list[str] = []
    ymin, ymax = float("inf"), float("-inf")
    for ch in text:
        name = cmap.get(ord(ch))
        if name is None:
            raise BuildError(f"{font.reader.file.name}: no glyph for {ch!r}")
        glyph = glyphs[name]
        if ch != " ":
            matrix = (scale, 0, 0, -scale, x, baseline)
            pen = SVGPathPen(glyphs, ntos=num)
            glyph.draw(TransformPen(pen, matrix))
            parts.append(pen.getCommands())
            bounds = BoundsPen(glyphs)
            glyph.draw(TransformPen(bounds, matrix))
            if bounds.bounds:
                ymin = min(ymin, bounds.bounds[1])
                ymax = max(ymax, bounds.bounds[3])
        x += glyph.width * scale + tracking
    return " ".join(parts), x - tracking, (ymin, ymax)


def svg_doc(width: float, height: float, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {num(width)} {num(height)}" '
        f'width="{num(width)}" height="{num(height)}">{body}</svg>'
    )


def build_wordmark(pal: dict[str, str]) -> tuple[str, float]:
    menu = TTFont(FONTS_DIR / "Q2PSX-Menu-Regular.ttf")
    size, shadow = 100.0, 4.0
    d, right, (ymin, ymax) = outline_run(menu, "Q2PSX-PC", size, 0.0, 0.0)
    # Glyph y runs downward after the flip; shift the cap top to y=0.
    top = ymin
    height = (ymax - top) + shadow
    body = (
        f'<g transform="translate(0 {num(-top)})">'
        f'<path d="{d}" fill="{pal["void"]}" fill-opacity="0.86" transform="translate(0 {num(shadow)})"/>'
        f'<path d="{d}" fill="{pal["white"]}"/></g>'
    )
    return svg_doc(right, height, body), right / height


def build_strap(pal: dict[str, str]) -> tuple[str, float]:
    advert = TTFont(FONTS_DIR / "Q2PSX-Advert-Regular.ttf")
    size = 33.0
    cap = 0.62 * size
    d1, r1, _ = outline_run(advert, "QUAKE II FOR THE PLAYSTATION", size, 0.0, cap)
    d2, r2, _ = outline_run(advert, "NATIVE ON MODERN PC", size, 0.0, cap + 46.0)
    rule_y, rule_h = 116.0, 3.0
    width = max(r1, r2, 560.0)
    body = (
        f'<path d="{d1}" fill="{pal["cyan"]}"/>'
        f'<path d="{d2}" fill="{pal["orange"]}"/>'
        f'<rect x="0" y="{num(rule_y)}" width="560" height="{num(rule_h)}" fill="{pal["blue"]}"/>'
        f'<rect x="0" y="{num(rule_y)}" width="110" height="{num(rule_h)}" fill="{pal["orange"]}"/>'
    )
    height = rule_y + rule_h
    return svg_doc(width, height, body), width / height


def system_font(*names: str) -> Path:
    for name in names:
        p = Path("C:/Windows/Fonts") / name
        if p.is_file():
            return p
    raise BuildError(f"none of {names} found; the feature lines are measured with Arial Bold and Consolas Bold")


def build_points(pal: dict[str, str]) -> tuple[str, float]:
    bold = ImageFont.truetype(str(system_font("arialbd.ttf", "ARIALBD.TTF")), 24)
    text_x, row, base = 48.0, 46.0, 19.0
    widest = max(bold.getlength(t) for _, t in POINTS)
    parts = []
    for i, (n, t) in enumerate(POINTS):
        y = base + i * row
        length = bold.getlength(t)
        parts.append(
            f'<text x="0" y="{num(y)}" font-family="Consolas, Menlo, \'DejaVu Sans Mono\', monospace" '
            f'font-weight="700" font-size="23" fill="{pal["orange"]}">{n}</text>'
            f'<text x="{num(text_x)}" y="{num(y)}" font-family="Arial, \'Liberation Sans\', Helvetica, sans-serif" '
            f'font-weight="700" font-size="24" fill="{pal["steel"]}" textLength="{num(length)}" '
            f'lengthAdjust="spacingAndGlyphs">{html.escape(t, quote=False)}</text>'
        )
    width = text_x + widest + 2
    height = base + 2 * row + 7
    return svg_doc(width, height, "".join(parts)), width / height


def build_scene() -> tuple[Image.Image, float]:
    """SECURITY at native resolution, HUD and left quarter cropped.

    The capture is a nearest-neighbour upscale of the renderer's frame, so
    the start of each run of identical columns and rows recovers the native
    pixels exactly. Returns the image and its display aspect (the native
    frame's pixels are not square)."""
    a = np.asarray(Image.open(CAPTURE).convert("RGB"))
    h, w = a.shape[:2]
    col_start = np.concatenate([[True], np.any(a[:, 1:] != a[:, :-1], axis=(0, 2))])
    row_start = np.concatenate([[True], np.any(a[1:] != a[:-1], axis=(1, 2))])
    cols, rows = np.where(col_start)[0], np.where(row_start)[0]
    native = a[rows][:, cols]
    nh, nw = native.shape[:2]
    keep_rows = int(round(nh * 0.80))  # same HUD crop as crop_scene_without_hud
    first_col = int(round(nw * 0.25))  # hidden under the title field anyway
    crop = native[:keep_rows, first_col:]
    # the frame ends in a strip of unlit border columns (13 at 683 wide); the
    # weapon and the walls all stop at its edge, so it goes too
    lit = np.where(crop.mean(axis=(0, 2)) >= 25)[0]
    crop = crop[:, : lit[-1] + 1]
    disp_w = w * (crop.shape[1] / nw)
    disp_h = h * (keep_rows / nh)
    return Image.fromarray(crop), disp_w / disp_h


def inline_asset(match: re.Match, problems: list[str]) -> str:
    target = (ASSET_DIR / match.group(1)).resolve()
    if ASSET_DIR.resolve() not in target.parents:
        problems.append(f"url(inline:{match.group(1)}) points outside {ASSET_DIR}")
        return match.group(0)
    if target.suffix not in INLINE_TYPES or not target.is_file():
        problems.append(f"url(inline:{match.group(1)}) is not a generated {'/'.join(INLINE_TYPES)} asset")
        return match.group(0)
    data = target.read_bytes()
    return f"url(data:{INLINE_TYPES[target.suffix]};base64,{base64.b64encode(data).decode('ascii')})"


def moddb_css(text: str, values: dict[str, str]) -> str:
    problems: list[str] = []
    for word in MODDB_AD_CLASSES:
        if word in text:
            problems.append(f"names {word!r} (ModDB silently drops the save, even for a comment)")
    css = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    for key, value in values.items():
        css = css.replace(key, value)
    css = INLINE_RE.sub(lambda m: inline_asset(m, problems), css)
    css = "\n".join(line.rstrip() for line in css.splitlines() if line.strip()) + "\n"
    if "__" in re.sub(r"base64,[A-Za-z0-9+/=]+", "", css):
        problems.append("an unfilled __PLACEHOLDER__")
    for ch, label in (("<", "less-than"), (">", "greater-than")):
        if ch in css:
            problems.append(f"a {label} character (ModDB rejects the whole field)")
    for ch in sorted(set(re.findall(r"[^\x00-\x7f]", css))):
        problems.append(f"the non-ASCII character {ch!r} (ModDB rejects it, and CSS escapes too)")
    if "\\" in css:
        problems.append("a backslash (ModDB rejects it, so no CSS escapes)")
    if "@import" in css:
        problems.append("an @import rule (ModDB rejects it)")
    if css.count("{") != css.count("}"):
        problems.append(f"{css.count('{')} opening braces against {css.count('}')} closing")
    for m in re.finditer(r"url\((?![\"']?(?:https://|data:))", css):
        problems.append(f"a url() that is neither https nor data: {css[m.start():m.start() + 50]!r}")
    if problems:
        raise BuildError(f"{SRC_CSS.relative_to(ROOT)}: " + "; ".join(problems))
    return css


def main() -> int:
    for need in (FONTS_DIR / "Q2PSX-Menu-Regular.ttf", FONTS_DIR / "Q2PSX-Advert-Regular.ttf", CAPTURE):
        if not need.is_file():
            print(f"missing {need}; build the fonts and run scripts/build_promo_kit.py --capture first", file=sys.stderr)
            return 1
    pal = palette()
    ASSET_DIR.mkdir(parents=True, exist_ok=True)

    wordmark, wordmark_aspect = build_wordmark(pal)
    strap, strap_aspect = build_strap(pal)
    points, points_aspect = build_points(pal)
    scene, scene_aspect = build_scene()
    (ASSET_DIR / "hero-wordmark.svg").write_text(wordmark, encoding="ascii")
    (ASSET_DIR / "hero-strap.svg").write_text(strap, encoding="ascii")
    (ASSET_DIR / "hero-points.svg").write_text(points, encoding="ascii")
    scene.save(ASSET_DIR / "hero-scene.webp", format="WEBP", lossless=True, quality=100, method=6)

    values = {
        "__WORDMARK_ASPECT__": f"{wordmark_aspect:.4f}",
        "__STRAP_ASPECT__": f"{strap_aspect:.4f}",
        "__POINTS_ASPECT__": f"{points_aspect:.4f}",
        "__SCENE_ASPECT__": f"{scene_aspect:.4f}",
    }
    try:
        css = moddb_css(SRC_CSS.read_text(encoding="utf-8"), values)
    except BuildError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    OUT_CSS.write_text(css, encoding="ascii", newline="\n")

    for f in sorted(ASSET_DIR.iterdir()):
        print(f"  asset  {f.name:20s} {f.stat().st_size / 1024:7.1f} KB")
    print(f"  scene  {scene.width}x{scene.height} native, display aspect {scene_aspect:.4f}")
    print(f"  wrote  {OUT_CSS.relative_to(ROOT)}  {len(css):,} characters")
    return 0


RELAY_PAGE = b"""<!doctype html>
<meta charset="utf-8">
<title>Q2PSX-PC ModDB theme relay</title>
<body style="background:#101932;color:#f4f6ff;font:15px Arial;padding:24px">
<p id="s">Fetching the theme...</p>
<script>
const to = new URLSearchParams(location.search).get('to') || 'https://www.moddb.com/mods/q2psx-pc';
fetch('/theme.css', {cache: 'no-store'}).then(r => r.text()).then(css => {
  document.getElementById('s').textContent = css.length + ' characters, going to ' + to;
  location.replace(to + '#q2psx-theme=' + encodeURIComponent(css));
});
</script>
"""


class RelayHandler(http.server.BaseHTTPRequestHandler):
    """Serves the relay page and the latest build, re-read on each request."""

    def do_GET(self) -> None:
        path = self.path.split("?")[0]
        if path == "/theme.css" and OUT_CSS.is_file():
            body, kind = OUT_CSS.read_bytes(), "text/css; charset=utf-8"
        elif path in ("/", "/relay.html"):
            body, kind = RELAY_PAGE, "text/html; charset=utf-8"
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)


def serve() -> None:
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 8765), RelayHandler)
    print("  relay  http://127.0.0.1:8765/?to=https://www.moddb.com/mods/q2psx-pc  (Ctrl+C stops)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    status = main()
    if status == 0 and "--serve" in sys.argv[1:]:
        serve()
    raise SystemExit(status)
