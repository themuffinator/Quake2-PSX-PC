#!/usr/bin/env python3
"""Build the curated Q2PSX-PC promotional visual kit in .branding/promo/.

Captures deterministic --headless screenshots from the staged local client
(.install/q2psx.exe) using the user's disc, then composes platform-tailored
promotional graphics for Reddit, Discord, and ModDB following docs/DESIGN.md
and the openQ4 instrument-plate presentation style.

No game artwork or rendered images are tracked in Git; all binary outputs live
under the gitignored .branding/promo/ directory.

Usage:
    python scripts/build_promo_kit.py --capture
    python scripts/build_promo_kit.py              # reuse existing captures
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
TOKENS_PATH = ROOT / "docs" / "design" / "tokens.json"
VERSION_PATH = ROOT / "VERSION"
BRAND_FONTS_DIR = ROOT / ".branding" / "fonts"
DEFAULT_EXE = ROOT / ".install" / "q2psx.exe"
DEFAULT_DISC = ROOT / ".install" / "disc" / "game.cue"
DEFAULT_OUT = ROOT / ".branding" / "promo"

SS = 4  # supersampling factor for chamfered plates and open rails


def hex_rgb(value: str) -> tuple[int, int, int]:
    v = value.lstrip("#")
    return (int(v[0:2], 16), int(v[2:4], 16), int(v[4:6], 16))


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_palette() -> dict[str, tuple[int, int, int]]:
    data = json.loads(TOKENS_PATH.read_text(encoding="utf-8"))
    return {k: hex_rgb(v["value"]) for k, v in data["colors"].items()}


def load_version() -> str:
    return VERSION_PATH.read_text(encoding="utf-8").strip()


def find_system_font(candidates: Iterable[str]) -> Path:
    win_fonts = Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts"
    search_dirs = [
        win_fonts,
        Path("/usr/share/fonts/truetype/dejavu"),
        Path("/usr/share/fonts/truetype/liberation"),
        Path("/System/Library/Fonts"),
        Path("/Library/Fonts"),
    ]
    for name in candidates:
        for d in search_dirs:
            p = d / name
            if p.is_file():
                return p
    raise FileNotFoundError(f"None of these system fonts were found: {list(candidates)}")


class FontBank:
    def __init__(self, brand_dir: Path) -> None:
        self.paths = {
            "menu": brand_dir / "Q2PSX-Menu-Regular.ttf",
            "advert": brand_dir / "Q2PSX-Advert-Regular.ttf",
            "hud": brand_dir / "Q2PSX-HUD-Pixel-Regular.ttf",
            "heading": find_system_font(["ARIALNB.TTF", "arialnb.ttf", "LiberationSansNarrow-Bold.ttf", "DejaVuSans-Bold.ttf"]),
            "bold": find_system_font(["arialbd.ttf", "ARIALBD.TTF", "LiberationSans-Bold.ttf", "DejaVuSans-Bold.ttf"]),
            "body": find_system_font(["arial.ttf", "ARIAL.TTF", "LiberationSans-Regular.ttf", "DejaVuSans.ttf"]),
            "mono_bold": find_system_font(["consolab.ttf", "CONSOLAB.TTF", "LiberationMono-Bold.ttf", "DejaVuSansMono-Bold.ttf"]),
            "mono": find_system_font(["consola.ttf", "CONSOLA.TTF", "LiberationMono-Regular.ttf", "DejaVuSansMono.ttf"]),
        }
        for key in ("menu", "advert", "hud"):
            if not self.paths[key].is_file():
                raise FileNotFoundError(f"Missing reconstructed brand font: {self.paths[key]}")
        self._cache: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}

    def get(self, role: str, size: int) -> ImageFont.FreeTypeFont:
        key = (role, size)
        if key not in self._cache:
            self._cache[key] = ImageFont.truetype(str(self.paths[role]), size)
        return self._cache[key]


# ---------------------------------------------------------------------------
# Deterministic --headless captures from Q2PSX-PC
# ---------------------------------------------------------------------------

CAPTURE_JOBS = [
    {
        "id": "security_wide_clean",
        "kind": "effects",
        "map": "SECURITY",
        "frames": 60,
        "caption": "SECURITY — widescreen auto aspect, clean 15-bit software render",
        "args": ["--map", "SECURITY", "--frames", "60", "--size", "1600x900", "--aspect", "auto", "--no-crt", "--no-bloom"],
    },
    {
        "id": "security_wide_crt_bloom",
        "kind": "effects",
        "map": "SECURITY",
        "frames": 60,
        "caption": "SECURITY — widescreen auto aspect, optional CRT + scene bloom",
        "args": ["--map", "SECURITY", "--frames", "60", "--size", "1600x900", "--aspect", "auto", "--crt", "--bloom"],
    },
    {
        "id": "security_43_clean",
        "kind": "effects",
        "map": "SECURITY",
        "frames": 60,
        "caption": "SECURITY — classic 4:3 aspect, clean 15-bit software render",
        "args": ["--map", "SECURITY", "--frames", "60", "--size", "1200x900", "--aspect", "4:3", "--no-crt", "--no-bloom"],
    },
    {
        "id": "security_43_crt_bloom",
        "kind": "effects",
        "map": "SECURITY",
        "frames": 60,
        "caption": "SECURITY — classic 4:3 aspect, optional CRT + scene bloom",
        "args": ["--map", "SECURITY", "--frames", "60", "--size", "1200x900", "--aspect", "4:3", "--crt", "--bloom"],
    },
    {
        "id": "boss1_rail_wide",
        "kind": "effects",
        "map": "BOSS1",
        "frames": 63,
        "caption": "BOSS1 — electric railgun discharge in widescreen",
        "args": ["--map", "BOSS1", "--frames", "63", "--weapon", "10", "--shoot", "--size", "1600x900", "--aspect", "auto", "--no-crt", "--no-bloom"],
    },
    {
        "id": "split4_matrix5_wide",
        "kind": "effects",
        "map": "MATRIX5",
        "frames": 90,
        "caption": "MATRIX5 — 4-player local split-screen Deathmatch",
        "args": ["--dm", "--dm-players", "4", "--map", "MATRIX5", "--frames", "90", "--size", "1600x900", "--aspect", "auto", "--no-crt", "--no-bloom"],
    },
    {
        "id": "base1_flare_clean",
        "kind": "effects",
        "map": "BASE1",
        "frames": 60,
        "caption": "BASE1 — native source-linked PlayStation lens flare (bloom off)",
        "args": ["--map", "BASE1", "--frames", "60", "--at", "-17392,-683,-18416", "--yaw", "256", "--size", "1600x900", "--aspect", "auto", "--no-crt", "--no-bloom"],
    },
    {
        "id": "base1_flare_crt_bloom",
        "kind": "effects",
        "map": "BASE1",
        "frames": 60,
        "caption": "BASE1 — native lens flare with optional CRT + bloom",
        "args": ["--map", "BASE1", "--frames", "60", "--at", "-17392,-683,-18416", "--yaw", "256", "--size", "1600x900", "--aspect", "auto", "--crt", "--bloom"],
    },
    {
        "id": "matrix5_sky_wide",
        "kind": "effects",
        "map": "MATRIX5",
        "frames": 180,
        "caption": "MATRIX5 — violet PlayStation sky and rusted rock walls",
        "args": ["--map", "MATRIX5", "--frames", "180", "--size", "1600x900", "--aspect", "auto", "--no-crt", "--no-bloom"],
    },
    {
        "id": "mission_base0_wide",
        "kind": "effects",
        "map": "BASE0",
        "frames": 60,
        "caption": "BASE0 — original PlayStation mission computer panel",
        "args": ["--map", "BASE0", "--frames", "60", "--objectives", "1", "--size", "1600x900", "--aspect", "auto", "--no-crt", "--no-bloom"],
    },
    {
        "id": "front_title_clean",
        "kind": "effects",
        "map": "QFRONT",
        "frames": 60,
        "caption": "Title menu — reconstructed PlayStation front end with host prompt",
        "args": ["--no-boot", "--frames", "60", "--size", "1200x900", "--aspect", "4:3", "--no-crt", "--no-bloom"],
    },
    {
        "id": "launcher_clean",
        "kind": "launcher",
        "map": "LAUNCHER",
        "frames": 0,
        "caption": "Built-in disc selector launcher",
        "args": ["--launcher"],
    },
]


def run_captures(exe: Path, disc: Path, out_dir: Path) -> list[dict]:
    cap_dir = out_dir / "captures"
    tmp_dir = ROOT / ".agents" / "temp" / "promo-capture-work"
    saves_root = tmp_dir / "saves"
    cap_dir.mkdir(parents=True, exist_ok=True)
    saves_root.mkdir(parents=True, exist_ok=True)

    records = []
    for job in CAPTURE_JOBS:
        jid = job["id"]
        save_dir = saves_root / jid
        save_dir.mkdir(parents=True, exist_ok=True)
        png_path = cap_dir / f"{jid}.png"

        if job["kind"] == "launcher":
            raw_path = tmp_dir / f"{jid}.bmp"
            cfg_path = tmp_dir / "launcher-empty.cfg"
            if cfg_path.exists():
                cfg_path.unlink()
            env = os.environ.copy()
            env["Q2PSX_LAUNCHER_CFG"] = str(cfg_path)
            cmd = [str(exe), "--launcher", "--headless", "--saves", str(save_dir), "--shot", str(raw_path)]
            res = subprocess.run(cmd, cwd=str(exe.parent), env=env, capture_output=True, text=True)
            recorded_cmd = ["q2psx.exe", "--launcher", "--headless", "--shot", f"{jid}.bmp"]
        else:
            raw_path = tmp_dir / f"{jid}.ppm"
            cmd = [
                str(exe),
                "--disc",
                str(disc),
                "--headless",
                "--saves",
                str(save_dir),
                "--shot-effects",
                str(raw_path),
                *job["args"],
            ]
            res = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True)
            recorded_cmd = ["q2psx.exe", "--disc", "<disc.cue>", "--headless", "--shot-effects", f"{jid}.ppm", *job["args"]]

        if res.returncode != 0 or not raw_path.is_file():
            raise RuntimeError(f"Capture {jid} failed (rc={res.returncode}): {res.stderr.strip()}")

        im = Image.open(raw_path).convert("RGB")
        im.save(png_path, optimize=True)
        records.append({
            "id": jid,
            "file": f"captures/{jid}.png",
            "map": job["map"],
            "frames": job["frames"],
            "caption": job["caption"],
            "dimensions": list(im.size),
            "sha256": sha256_file(png_path),
            "command": recorded_cmd,
        })
        print(f"  captured {jid:26s} {im.size[0]}x{im.size[1]}")
    return records


# ---------------------------------------------------------------------------
# Vector & compositing helpers
# ---------------------------------------------------------------------------

def fit_cover(im: Image.Image, tw: int, th: int, anchor_x: float = 0.5, anchor_y: float = 0.5) -> Image.Image:
    """Scale and crop `im` to fill `(tw, th)` cleanly without distortion."""
    sw, sh = im.size
    scale = max(tw / sw, th / sh)
    nw, nh = max(tw, round(sw * scale)), max(th, round(sh * scale))
    resized = im.resize((nw, nh), Image.Resampling.LANCZOS)
    ox = int(round((nw - tw) * anchor_x))
    oy = int(round((nh - th) * anchor_y))
    return resized.crop((ox, oy, ox + tw, oy + th))


def fit_contain(im: Image.Image, tw: int, th: int) -> Image.Image:
    sw, sh = im.size
    scale = min(tw / sw, th / sh)
    nw, nh = max(1, round(sw * scale)), max(1, round(sh * scale))
    return im.resize((nw, nh), Image.Resampling.LANCZOS)


def vertical_gradient(w: int, h: int, top: tuple[int, int, int], bottom: tuple[int, int, int]) -> Image.Image:
    grad = Image.new("RGB", (1, h))
    px = grad.load()
    for y in range(h):
        t = y / max(1, h - 1)
        px[0, y] = tuple(int(round(a + (b - a) * t)) for a, b in zip(top, bottom))
    return grad.resize((w, h), Image.Resampling.BILINEAR)


def horizontal_gradient_rgba(
    w: int,
    h: int,
    left: tuple[int, int, int, int],
    right: tuple[int, int, int, int],
) -> Image.Image:
    grad = Image.new("RGBA", (w, 1))
    px = grad.load()
    for x in range(w):
        t = x / max(1, w - 1)
        px[x, 0] = tuple(int(round(a + (b - a) * t)) for a, b in zip(left, right))
    return grad.resize((w, h), Image.Resampling.BILINEAR)


def draw_text_tracked(
    draw: ImageDraw.ImageDraw,
    pos: tuple[float, float],
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: tuple[int, int, int] | tuple[int, int, int, int],
    tracking: float = 0.0,
) -> float:
    x, y = pos
    for i, ch in enumerate(text):
        draw.text((x, y), ch, font=font, fill=fill)
        adv = draw.textlength(ch, font=font)
        x += adv + (tracking if i < len(text) - 1 else 0.0)
    return x - pos[0]


def measure_tracked(font: ImageFont.FreeTypeFont, text: str, tracking: float = 0.0) -> float:
    if not text:
        return 0.0
    dummy = ImageDraw.Draw(Image.new("L", (1, 1)))
    return sum(dummy.textlength(ch, font=font) for ch in text) + tracking * max(0, len(text) - 1)


def plate_polygon(x0: float, y0: float, x1: float, y1: float, deep: float, slight: float) -> list[tuple[float, float]]:
    """Asymmetric 45-degree chamfered instrument plate (deep cuts TL & BR)."""
    return [
        (x0 + deep, y0),
        (x1 - slight, y0),
        (x1, y0 + slight),
        (x1, y1 - deep),
        (x1 - deep, y1),
        (x0 + slight, y1),
        (x0, y1 - slight),
        (x0, y0 + deep),
    ]


def polyline_length(points: list[tuple[float, float]]) -> float:
    return sum(math.dist(a, b) for a, b in zip(points, points[1:]))


def draw_fading_polyline(
    draw: ImageDraw.ImageDraw,
    points: list[tuple[float, float]],
    width: float,
    color: tuple[int, int, int],
    fade: float,
) -> None:
    """OpenQ4-style instrument rail fading cleanly to zero alpha at both ends."""
    total = polyline_length(points)
    fade_len = max(total * fade, 1.0)
    step = max(width * 0.45, 1.0)
    travelled = 0.0
    w_int = max(int(round(width)), 1)
    for a, b in zip(points, points[1:]):
        seg = math.dist(a, b)
        n = max(int(seg / step), 1)
        for i in range(n):
            t0, t1 = i / n, (i + 1) / n
            p0 = (a[0] + (b[0] - a[0]) * t0, a[1] + (b[1] - a[1]) * t0)
            p1 = (a[0] + (b[0] - a[0]) * t1, a[1] + (b[1] - a[1]) * t1)
            d = travelled + seg * (t0 + t1) / 2
            alpha = min(1.0, d / fade_len, (total - d) / fade_len)
            alpha = alpha * alpha * (3.0 - 2.0 * alpha)
            draw.line([p0, p1], fill=(*color, int(255 * alpha)), width=w_int)
        travelled += seg
    r = width / 2.0
    for p in points[1:-1]:
        draw.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=(*color, 255))


def frame_instrument_plate(src: Image.Image, pal: dict[str, tuple[int, int, int]]) -> Image.Image:
    """Frame a screenshot in the Q2PSX cobalt/cyan/orange instrument-plate style.

    Inspired directly by openQ4's tools/assets/frame_readme_images.py, re-keyed
    to Q2PSX-PC's docs/DESIGN.md cobalt/cyan atmosphere and orange signal markers.
    """
    w, h = src.size
    unit = min(w, h)
    pad = round(unit * 0.048)
    gap = max(round(unit * 0.012), 4)
    deep = round(unit * 0.056)
    slight = round(unit * 0.018)
    rail_w = max(unit * 0.0046, 2.0)
    notch = round(unit * 0.013)

    cw, ch = w + 2 * pad, h + 2 * pad
    x0, y0, x1, y1 = float(pad), float(pad), float(pad + w), float(pad + h)

    # Supersampled plate mask
    mask_ss = Image.new("L", (cw * SS, ch * SS), 0)
    ImageDraw.Draw(mask_ss).polygon(
        [(x * SS, y * SS) for x, y in plate_polygon(x0, y0, x1, y1, deep, slight)],
        fill=255,
    )
    mask = mask_ss.resize((cw, ch), Image.Resampling.LANCZOS)

    # Subtle cobalt/cyan rim glow inside the chamfered border
    plate = Image.new("RGB", (cw, ch), (0, 0, 0))
    plate.paste(src.convert("RGB"), (pad, pad))
    edge = ImageChops.subtract(mask, mask.filter(ImageFilter.MinFilter(3)))
    rim_radius = max(unit * 0.026, 4.0)
    rim = edge.filter(ImageFilter.GaussianBlur(rim_radius))
    rim = rim.point(lambda v: min(255, int(v * 6.0)))
    rim = ImageChops.multiply(rim, mask)
    rim_color = (0x55, 0x82, 0xE6)
    rim_rgb = Image.merge("RGB", [rim.point(lambda v, c=c: int(v * c * 0.36 / 255)) for c in rim_color])
    plate = ImageChops.add(plate, rim_rgb)

    # Crisp 1px inner hairline on the chamfered edge for clean separation on dark themes
    hair_ss = Image.new("RGBA", (cw * SS, ch * SS), (0, 0, 0, 0))
    poly_ss = [(x * SS, y * SS) for x, y in plate_polygon(x0, y0, x1, y1, deep, slight)]
    ImageDraw.Draw(hair_ss).polygon(poly_ss, outline=(*pal["cyan"], 95), width=max(SS, 4))
    hair = hair_ss.resize((cw, ch), Image.Resampling.LANCZOS)

    out = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    out.paste(plate, (0, 0), mask)
    out = Image.alpha_composite(out, hair)

    # Open chamfered outer rails (cobalt/cyan rail, orange signal triangles)
    rails_ss = Image.new("RGBA", (cw * SS, ch * SS), (0, 0, 0, 0))
    draw = ImageDraw.Draw(rails_ss)
    o = gap + rail_w / 2.0
    o45 = o * math.sqrt(2.0)

    rail_color = (0x5C, 0x8E, 0xE8)
    marker_color = pal["orange"]

    # Top-left open rail
    tl_n0 = x0 + deep + w * 0.11
    tl_n1 = tl_n0 + w * 0.085
    tl_pts = [
        (x0 - o, y0 + deep + h * 0.34),
        (x0 - o, y0 + deep + (o45 - o)),
        (x0 + deep + (o45 - o), y0 - o),
        (tl_n0, y0 - o),
        (tl_n0 + notch, y0 - o - notch),
        (tl_n1, y0 - o - notch),
        (tl_n1 + notch, y0 - o),
        (x0 + w * 0.62, y0 - o),
    ]
    draw_fading_polyline(draw, [(x * SS, y * SS) for x, y in tl_pts], rail_w * SS, rail_color, fade=0.22)

    # Orange triangular indicator beside top-left notch
    tri = max(round(unit * 0.015), 8)
    tx = tl_n1 + notch + gap * 1.4
    ty = y0 - o - notch * 0.15
    draw.polygon(
        [(tx * SS, (ty - tri) * SS), ((tx + tri) * SS, (ty - tri) * SS), ((tx + tri) * SS, ty * SS)],
        fill=(*marker_color, 255),
    )

    # Bottom-right open rail
    br_n0 = x1 - deep - w * 0.11
    br_n1 = br_n0 - w * 0.085
    br_pts = [
        (x1 + o, y1 - deep - h * 0.34),
        (x1 + o, y1 - deep - (o45 - o)),
        (x1 - deep - (o45 - o), y1 + o),
        (br_n0, y1 + o),
        (br_n0 - notch, y1 + o + notch),
        (br_n1, y1 + o + notch),
        (br_n1 - notch, y1 + o),
        (x1 - w * 0.62, y1 + o),
    ]
    draw_fading_polyline(draw, [(x * SS, y * SS) for x, y in br_pts], rail_w * SS, rail_color, fade=0.22)

    bx = br_n1 - notch - gap * 1.4
    by = y1 + o + notch * 0.15
    draw.polygon(
        [(bx * SS, (by + tri) * SS), ((bx - tri) * SS, (by + tri) * SS), ((bx - tri) * SS, by * SS)],
        fill=(*marker_color, 255),
    )

    # Subtle slight-corner tick marks at top-right & bottom-left
    tick_len = round(unit * 0.024)
    tr_pts = [
        (x1 - slight - tick_len, y0 - o),
        (x1 - slight + (o45 - o), y0 - o),
        (x1 + o, y0 + slight - (o45 - o)),
        (x1 + o, y0 + slight + tick_len),
    ]
    bl_pts = [
        (x0 + slight + tick_len, y1 + o),
        (x0 + slight - (o45 - o), y1 + o),
        (x0 - o, y1 - slight + (o45 - o)),
        (x0 - o, y1 - slight - tick_len),
    ]
    for pts in (tr_pts, bl_pts):
        draw_fading_polyline(draw, [(x * SS, y * SS) for x, y in pts], rail_w * 0.85 * SS, pal["cyan"], fade=0.35)

    rails = rails_ss.resize((cw, ch), Image.Resampling.LANCZOS)
    return Image.alpha_composite(out, rails)


def draw_corner_pill(
    im: Image.Image,
    x: int,
    y: int,
    text: str,
    fonts: FontBank,
    pal: dict[str, tuple[int, int, int]],
    accent: tuple[int, int, int],
    font_size: int = 22,
) -> None:
    """Crisp openQ4-style corner label pill on comparison frames."""
    overlay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    f = fonts.get("mono_bold", font_size)
    bbox = d.textbbox((0, 0), text, font=f)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    px, py = 16, 10
    bw, bh = tw + px * 2 + 10, th + py * 2
    cut = 10
    poly = [
        (x + cut, y),
        (x + bw, y),
        (x + bw, y + bh - cut),
        (x + bw - cut, y + bh),
        (x, y + bh),
        (x, y + cut),
    ]
    d.polygon(poly, fill=(*pal["void"], 218), outline=(*accent, 235), width=2)
    # Small accent bar inside left edge
    d.rectangle([x + 6, y + 8, x + 10, y + bh - 8], fill=(*accent, 255))
    d.text((x + px + 4 - bbox[0], y + py - bbox[1]), text, font=f, fill=(*pal["white"], 255))
    im.alpha_composite(overlay)


def crop_scene_without_hud(im: Image.Image, keep_top: float = 0.80) -> Image.Image:
    """Keep the unobstructed architectural scene above the bottom HUD bar for key art."""
    w, h = im.size
    return im.crop((0, 0, w, max(1, int(round(h * keep_top)))))


def build_side_by_side(
    left_im: Image.Image,
    right_im: Image.Image,
    left_label: str,
    right_label: str,
    fonts: FontBank,
    pal: dict[str, tuple[int, int, int]],
    panel_height: int = 560,
    header_bar: bool = False,
) -> Image.Image:
    """Exact-aspect side-by-side comparison canvas with zero horizontal cropping."""
    div = 6
    bar_h = 44 if header_bar else 0
    lw = round(panel_height * left_im.width / left_im.height)
    rw = round(panel_height * right_im.width / right_im.height)
    tw, th = lw + div + rw, panel_height + bar_h

    canvas = Image.new("RGBA", (tw, th), (*pal["void"], 255))
    l_img = left_im.resize((lw, panel_height), Image.Resampling.LANCZOS).convert("RGBA")
    r_img = right_im.resize((rw, panel_height), Image.Resampling.LANCZOS).convert("RGBA")
    canvas.paste(l_img, (0, bar_h))
    canvas.paste(r_img, (lw + div, bar_h))

    d = ImageDraw.Draw(canvas)
    if header_bar:
        d.rectangle([0, 0, tw, bar_h - 1], fill=(*pal["navy"], 255))
        d.line([(0, bar_h - 1), (tw, bar_h - 1)], fill=(*pal["blue"], 210), width=2)
        f_hdr = fonts.get("mono_bold", 18)
        d.rectangle([28, 12, 33, bar_h - 12], fill=(*pal["cyan"], 255))
        d.text((44, 12), left_label, font=f_hdr, fill=(*pal["white"], 255))
        d.rectangle([lw + div + 20, 12, lw + div + 25, bar_h - 12], fill=(*pal["orange"], 255))
        d.text((lw + div + 36, 12), right_label, font=f_hdr, fill=(*pal["white"], 255))

    d.rectangle([lw, 0, lw + div - 1, th], fill=(*pal["void"], 255))
    d.line([(lw + div // 2, 0), (lw + div // 2, th)], fill=(*pal["blue"], 200), width=2)

    if not header_bar:
        pill_sz = max(16, round(panel_height * 0.034))
        draw_corner_pill(canvas, 20, 18, left_label, fonts, pal, pal["cyan"], font_size=pill_sz)
        draw_corner_pill(canvas, lw + div + 20, 18, right_label, fonts, pal, pal["orange"], font_size=pill_sz)
    return canvas


# ---------------------------------------------------------------------------
# Brand & platform promo composers
# ---------------------------------------------------------------------------

def build_transparent_banner(fonts: FontBank, pal: dict[str, tuple[int, int, int]]) -> Image.Image:
    """Transparent header banner (1200x360), Q2PSX counterpart to openQ4 banner.png."""
    W, H = 1200, 360
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))

    # Supersampled slanted metallic cobalt-violet backing plate behind the wordmark
    plate_ss = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    pd = ImageDraw.Draw(plate_ss)

    # Outer skewed trapezoid plate
    skew = 44
    x0, y0, x1, y1 = 110, 46, 1090, 232
    poly = [
        (x0 + skew, y0),
        (x1, y0),
        (x1 - skew, y1),
        (x0, y1),
    ]
    # Soft dark drop shadow so the plate floats cleanly on light and dark pages
    shad_ss = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    ImageDraw.Draw(shad_ss).polygon([(x * SS, (y + 10) * SS) for x, y in poly], fill=(4, 7, 16, 185))
    shad = shad_ss.resize((W, H), Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(14))
    out = Image.alpha_composite(out, shad)

    # Plate gradient fill (deep navy -> cobalt -> violet)
    grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gx = Image.new("RGB", (W, 1))
    gpx = gx.load()
    for x in range(W):
        t = max(0.0, min(1.0, (x - x0) / (x1 - x0)))
        if t < 0.62:
            u = t / 0.62
            c = tuple(int(a + (b - a) * u) for a, b in zip(pal["navy"], pal["blue"]))
        else:
            u = (t - 0.62) / 0.38
            c = tuple(int(a + (b - a) * u) for a, b in zip(pal["blue"], pal["violet"]))
        gpx[x, 0] = c
    grad_rgb = gx.resize((W, H), Image.Resampling.BILINEAR)
    # Subtle vertical darkening toward bottom
    v_shade = vertical_gradient(W, H, (255, 255, 255), (170, 182, 210))
    grad_rgb = ImageChops.multiply(grad_rgb, v_shade)

    mask_ss = Image.new("L", (W * SS, H * SS), 0)
    ImageDraw.Draw(mask_ss).polygon([(x * SS, y * SS) for x, y in poly], fill=255)
    mask = mask_ss.resize((W, H), Image.Resampling.LANCZOS)
    grad.paste(grad_rgb, (0, 0), mask)
    out = Image.alpha_composite(out, grad)

    # Crisp diagonal signal accent wedge on right end in orange
    wedge_ss = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    wd = ImageDraw.Draw(wedge_ss)
    w_poly = [
        (x1 - 36, y0),
        (x1, y0),
        (x1 - skew, y1),
        (x1 - skew - 36, y1),
    ]
    wd.polygon([(x * SS, y * SS) for x, y in w_poly], fill=(*pal["orange"], 255))
    # Cyan top-left technical border outline
    pd.polygon([(x * SS, y * SS) for x, y in poly], outline=(*pal["cyan"], 215), width=3 * SS)
    out = Image.alpha_composite(out, wedge_ss.resize((W, H), Image.Resampling.LANCZOS))
    out = Image.alpha_composite(out, plate_ss.resize((W, H), Image.Resampling.LANCZOS))

    # Bold Q2PSX-PC wordmark centered inside plate with dark outline for universal legibility
    txt_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    td = ImageDraw.Draw(txt_layer)
    f_title = fonts.get("menu", 92)
    title = "Q2PSX-PC"
    tb = td.textbbox((0, 0), title, font=f_title)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    tx = (W - tw) / 2 - tb[0] - 10
    ty = (y0 + y1 - th) / 2 - tb[1] - 2
    td.text((tx, ty + 4), title, font=f_title, fill=(*pal["void"], 210))
    td.text((tx, ty), title, font=f_title, fill=(*pal["white"], 255), stroke_width=3, stroke_fill=(*pal["void"], 235))

    # Crisp dark pill strip below for the angular strapline (guarantees high contrast on both light & dark themes)
    strap = "QUAKE II FOR THE PLAYSTATION  /  NATIVE ON PC"
    f_strap = fonts.get("advert", 25)
    sb = td.textbbox((0, 0), strap, font=f_strap)
    sw, sh = sb[2] - sb[0], sb[3] - sb[1]
    pill_w, pill_h = int(sw + 76), int(sh + 30)
    px0 = (W - pill_w) // 2
    py0 = 258
    cut = 14
    pill_poly = [
        (px0 + cut, py0),
        (px0 + pill_w, py0),
        (px0 + pill_w - cut, py0 + pill_h),
        (px0, py0 + pill_h),
    ]
    td.polygon(pill_poly, fill=(*pal["void"], 238), outline=(*pal["blue"], 220), width=2)
    sx = (W - sw) / 2 - sb[0]
    sy = py0 + (pill_h - sh) / 2 - sb[1] - 1
    td.text((sx, sy), strap, font=f_strap, fill=(*pal["orange"], 255))

    return Image.alpha_composite(out, txt_layer)


def build_square_avatar(
    sec_im: Image.Image,
    fonts: FontBank,
    pal: dict[str, tuple[int, int, int]],
) -> Image.Image:
    """1080x1080 square project icon / ModDB avatar / Discord server icon."""
    S = 1080
    base = vertical_gradient(S, S, pal["void"], pal["navy"]).convert("RGBA")

    # Subtle dark-blended cobalt machinery backdrop (HUD cropped out) in upper 62%
    bg_crop = fit_cover(crop_scene_without_hud(sec_im, 0.78), S, S, 0.5, 0.30).convert("RGBA")
    bg_dark = Image.blend(Image.new("RGBA", (S, S), (*pal["void"], 255)), bg_crop, 0.28)
    fade_mask = Image.new("L", (1, S))
    fpx = fade_mask.load()
    for y in range(S):
        t = y / (S - 1)
        a = int(255 * max(0.0, 1.0 - (t / 0.78) ** 1.6))
        fpx[0, y] = a
    fade_mask = fade_mask.resize((S, S))
    base.paste(bg_dark, (0, 0), fade_mask)

    # Chamfered inner emblem frame
    ov_ss = Image.new("RGBA", (S * SS, S * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov_ss)
    m = 68
    poly = plate_polygon(m, m, S - m, S - m, 110, 34)
    d.polygon([(x * SS, y * SS) for x, y in poly], fill=(*pal["navy"], 178), outline=(*pal["blue"], 255), width=6 * SS)
    inner = plate_polygon(m + 20, m + 20, S - m - 20, S - m - 20, 96, 28)
    d.polygon([(x * SS, y * SS) for x, y in inner], outline=(*pal["cyan"], 120), width=2 * SS)

    # Horizontal violet accent band across mid-frame
    d.rectangle([(m + 24) * SS, 444 * SS, (S - m - 24) * SS, 650 * SS], fill=(*pal["violet"], 135))
    # Bold orange signal bar
    d.rectangle([168 * SS, 706 * SS, 424 * SS, 728 * SS], fill=(*pal["orange"], 255))
    d.rectangle([442 * SS, 713 * SS, 912 * SS, 721 * SS], fill=(*pal["blue"], 215))

    base = Image.alpha_composite(base, ov_ss.resize((S, S), Image.Resampling.LANCZOS))

    # Large geometric lockup comfortably inside the chamfered border with clear space
    td = ImageDraw.Draw(base)
    f_q2 = fonts.get("menu", 142)
    f_pc = fonts.get("menu", 104)
    f_sub = fonts.get("advert", 36)

    t1 = "Q2PSX"
    b1 = td.textbbox((0, 0), t1, font=f_q2)
    w1 = b1[2] - b1[0]
    td.text(((S - w1) / 2 - b1[0], 292 - b1[1] + 5), t1, font=f_q2, fill=(*pal["void"], 215))
    td.text(((S - w1) / 2 - b1[0], 292 - b1[1]), t1, font=f_q2, fill=(*pal["white"], 255))

    t2 = "PC"
    b2 = td.textbbox((0, 0), t2, font=f_pc)
    w2 = b2[2] - b2[0]
    td.text(((S - w2) / 2 - b2[0], 496 - b2[1] + 4), t2, font=f_pc, fill=(*pal["void"], 215))
    td.text(((S - w2) / 2 - b2[0], 496 - b2[1]), t2, font=f_pc, fill=(*pal["cyan"], 255))

    t3 = "PLAYSTATION EDITION"
    b3 = td.textbbox((0, 0), t3, font=f_sub)
    w3 = b3[2] - b3[0]
    td.text(((S - w3) / 2 - b3[0], 778 - b3[1]), t3, font=f_sub, fill=(*pal["orange"], 255))

    f_tag = fonts.get("mono_bold", 26)
    t4 = "NATIVE PC RECREATION"
    b4 = td.textbbox((0, 0), t4, font=f_tag)
    w4 = b4[2] - b4[0]
    td.text(((S - w4) / 2 - b4[0], 852 - b4[1]), t4, font=f_tag, fill=(*pal["steel"], 235))
    return base.convert("RGB")


def build_hero_16x9(
    sec_im: Image.Image,
    fonts: FontBank,
    pal: dict[str, tuple[int, int, int]],
    version: str,
    size: tuple[int, int] = (1920, 1080),
) -> Image.Image:
    """Flagship 16:9 hero cover art following docs/DESIGN.md §§05-09 & 18."""
    W, H = size
    sx, sy = W / 1920.0, H / 1080.0
    canvas = vertical_gradient(W, H, pal["void"], pal["navy"]).convert("RGBA")

    # Right-side SECURITY blue machinery vista (HUD cropped out per docs/DESIGN.md cover)
    scene_w = int(W * 0.64)
    clean_sec = crop_scene_without_hud(sec_im, 0.80)
    scene = fit_cover(clean_sec, scene_w, H - int(112 * sy), anchor_x=0.64, anchor_y=0.50).convert("RGBA")
    # Smooth horizontal feather on the left edge of the scene into the navy title field
    mask = Image.new("L", (scene_w, 1))
    mpx = mask.load()
    fade_px = int(scene_w * 0.42)
    for x in range(scene_w):
        if x < fade_px:
            t = x / max(1, fade_px)
            mpx[x, 0] = int(255 * (t * t * (3.0 - 2.0 * t)))
        else:
            mpx[x, 0] = 255
    mask = mask.resize((scene_w, scene.height))
    canvas.paste(scene, (W - scene_w, 0), mask)

    # Darken bottom strip subtly for crisp spec footer
    bot_h = int(112 * sy)
    bot_ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bot_ov)
    bd.rectangle([0, H - bot_h, W, H], fill=(*pal["void"], 244))
    bd.line([(0, H - bot_h), (W, H - bot_h)], fill=(*pal["blue"], 210), width=max(2, round(2 * sy)))
    # Top violet accent bar
    bd.rectangle([0, 0, W, max(6, round(10 * sy))], fill=(*pal["violet"], 255))

    # Left vertical structural accent strip
    left_x = int(96 * sx)
    bd.rectangle([0, 0, int(18 * sx), H], fill=(*pal["blue"], 255))
    bd.rectangle([0, int(156 * sy), int(18 * sx), int(254 * sy)], fill=(*pal["orange"], 255))

    # Subtle chamfered badge for release version
    bx0, by0 = left_x, int(156 * sy)
    badge_txt = f"RELEASE {version}  ·  OPEN SOURCE (GPLv2)"
    f_badge = fonts.get("mono_bold", max(14, round(22 * sy)))
    bb = bd.textbbox((0, 0), badge_txt, font=f_badge)
    bw = int((bb[2] - bb[0]) + 44 * sx)
    bh = int((bb[3] - bb[1]) + 22 * sy)
    cut = max(8, round(12 * sy))
    bd.polygon(
        [(bx0 + cut, by0), (bx0 + bw, by0), (bx0 + bw - cut, by0 + bh), (bx0, by0 + bh)],
        fill=(*pal["orange"], 255),
    )
    bd.text((bx0 + 22 * sx - bb[0], by0 + (bh - (bb[3] - bb[1])) / 2 - bb[1]), badge_txt, font=f_badge, fill=(*pal["ink"], 255))

    # Main identifier: Q2PSX-PC (sized to stay inside the calm left dark region)
    f_id = fonts.get("menu", max(40, round(98 * sy)))
    id_y = int(248 * sy)
    bd.text((left_x, id_y + 4), "Q2PSX-PC", font=f_id, fill=(*pal["void"], 220))
    bd.text((left_x, id_y), "Q2PSX-PC", font=f_id, fill=(*pal["white"], 255))

    # Angular advert strapline
    f_strap = fonts.get("advert", max(16, round(33 * sy)))
    strap_y = int(384 * sy)
    bd.text((left_x + 2, strap_y), "QUAKE II FOR THE PLAYSTATION", font=f_strap, fill=(*pal["cyan"], 255))
    bd.text((left_x + 2, strap_y + int(46 * sy)), "NATIVE ON MODERN PC", font=f_strap, fill=(*pal["orange"], 255))

    # Structural blue rule
    rule_y = int(500 * sy)
    bd.rectangle([left_x, rule_y, left_x + int(560 * sx), rule_y + max(2, round(3 * sy))], fill=(*pal["blue"], 220))
    bd.rectangle([left_x, rule_y, left_x + int(110 * sx), rule_y + max(2, round(3 * sy))], fill=(*pal["orange"], 255))

    # Concise project promise & 3 crisp feature lines
    f_lead = fonts.get("body", max(15, round(29 * sy)))
    lead_lines = [
        "Hammerhead's 1999 PS1 edition, recreated natively",
        "in C11 + SDL3. Reads your own PAL or US disc.",
    ]
    ly = int(552 * sy)
    for line in lead_lines:
        bd.text((left_x, ly), line, font=f_lead, fill=(*pal["white"], 242))
        ly += int(42 * sy)

    f_bullet = fonts.get("bold", max(14, round(24 * sy)))
    bullets = [
        ("01", "Widescreen auto-FOV & optional CRT + scene bloom"),
        ("02", "Full campaign, movies, XA audio & 4-player split-screen"),
        ("03", "Mouse + keyboard, gamepads & DualShock rumble"),
    ]
    f_num = fonts.get("mono_bold", max(14, round(23 * sy)))
    by = int(678 * sy)
    for num, text in bullets:
        bd.text((left_x, by), num, font=f_num, fill=(*pal["orange"], 255))
        bd.text((left_x + int(48 * sx), by), text, font=f_bullet, fill=(*pal["steel"], 255))
        by += int(46 * sy)

    # Bottom technical bar
    f_foot_l = fonts.get("mono_bold", max(13, round(22 * sy)))
    f_foot_r = fonts.get("mono", max(12, round(20 * sy)))
    fy = H - bot_h + int((bot_h - 26 * sy) / 2)
    bd.text(
        (left_x, fy),
        "WINDOWS x64   ·   LINUX x64   ·   MACOS APPLE SILICON",
        font=f_foot_l,
        fill=(*pal["cyan"], 255),
    )
    right_txt = "NO GAME DATA INCLUDED  ·  BRING YOUR OWN PS1 DISC"
    rb = bd.textbbox((0, 0), right_txt, font=f_foot_r)
    bd.text((W - int(96 * sx) - (rb[2] - rb[0]), fy + 2), right_txt, font=f_foot_r, fill=(*pal["steel"], 230))

    canvas = Image.alpha_composite(canvas, bot_ov)
    return canvas.convert("RGB")


def build_social_card_1200x630(
    sec_im: Image.Image,
    fonts: FontBank,
    pal: dict[str, tuple[int, int, int]],
    version: str,
) -> Image.Image:
    """Recomposed 1200x630 social / OpenGraph / Discord embed card (docs/DESIGN.md §09)."""
    W, H = 1200, 630
    canvas = vertical_gradient(W, H, pal["void"], pal["navy"]).convert("RGBA")

    scene_w = 700
    clean_sec = crop_scene_without_hud(sec_im, 0.80)
    scene = fit_cover(clean_sec, scene_w, H - 70, anchor_x=0.64, anchor_y=0.50).convert("RGBA")
    mask = Image.new("L", (scene_w, 1))
    mpx = mask.load()
    fade_px = 340
    for x in range(scene_w):
        t = min(1.0, x / fade_px)
        mpx[x, 0] = int(255 * (t * t * (3.0 - 2.0 * t)))
    canvas.paste(scene, (W - scene_w, 0), mask.resize((scene_w, H - 70)))

    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.rectangle([0, 0, W, 8], fill=(*pal["violet"], 255))
    d.rectangle([0, 0, 14, H], fill=(*pal["blue"], 255))
    d.rectangle([0, 74, 14, 138], fill=(*pal["orange"], 255))

    # Bottom footer strip
    d.rectangle([0, H - 70, W, H], fill=(*pal["void"], 244))
    d.line([(0, H - 70), (W, H - 70)], fill=(*pal["blue"], 210), width=2)

    lx = 64
    # Version pill
    f_b = fonts.get("mono_bold", 18)
    bt = f"RELEASE {version}  ·  GPLv2"
    bb = d.textbbox((0, 0), bt, font=f_b)
    bw, bh = (bb[2] - bb[0]) + 32, (bb[3] - bb[1]) + 18
    d.polygon([(lx + 10, 74), (lx + bw, 74), (lx + bw - 10, 74 + bh), (lx, 74 + bh)], fill=(*pal["orange"], 255))
    d.text((lx + 16 - bb[0], 74 + 9 - bb[1]), bt, font=f_b, fill=(*pal["ink"], 255))

    f_id = fonts.get("menu", 72)
    d.text((lx, 144 + 3), "Q2PSX-PC", font=f_id, fill=(*pal["void"], 220))
    d.text((lx, 144), "Q2PSX-PC", font=f_id, fill=(*pal["white"], 255))

    f_s = fonts.get("advert", 24)
    d.text((lx + 2, 244), "QUAKE II FOR THE PLAYSTATION", font=f_s, fill=(*pal["cyan"], 255))
    d.text((lx + 2, 282), "NATIVE PC RECREATION", font=f_s, fill=(*pal["orange"], 255))

    d.rectangle([lx, 336, lx + 430, 339], fill=(*pal["blue"], 225))
    d.rectangle([lx, 336, lx + 86, 339], fill=(*pal["orange"], 255))

    f_body = fonts.get("bold", 21)
    lines = [
        "Widescreen  ·  4-Player Split-Screen",
        "Optional CRT & Bloom  ·  Mouse + Gamepad",
        "Full Campaign, Movies & XA Music",
    ]
    y = 366
    for line in lines:
        d.text((lx, y), line, font=f_body, fill=(*pal["steel"], 255))
        y += 38

    f_foot = fonts.get("mono_bold", 17)
    d.text((lx, H - 46), "WINDOWS  ·  LINUX  ·  MACOS", font=f_foot, fill=(*pal["cyan"], 255))
    rt = "BRING YOUR OWN PS1 DISC (PAL / USA)"
    rb = d.textbbox((0, 0), rt, font=f_foot)
    d.text((W - 64 - (rb[2] - rb[0]), H - 46), rt, font=f_foot, fill=(*pal["steel"], 230))

    return Image.alpha_composite(canvas, ov).convert("RGB")


def build_moddb_header(
    sec_im: Image.Image,
    rail_im: Image.Image,
    fonts: FontBank,
    pal: dict[str, tuple[int, int, int]],
    version: str,
    size: tuple[int, int] = (1920, 756),
) -> Image.Image:
    """Wide ModDB profile header (exact 940x370 ratio at 2x or 1x)."""
    W, H = size
    sx, sy = W / 1920.0, H / 756.0
    canvas = vertical_gradient(W, H, pal["void"], pal["navy"]).convert("RGBA")

    # Right half: HUD-cropped SECURITY vista blended smoothly; far right slice: BOSS1 railgun discharge
    scene_w = int(W * 0.62)
    clean_sec = crop_scene_without_hud(sec_im, 0.80)
    clean_rail = crop_scene_without_hud(rail_im, 0.80)
    scene = fit_cover(clean_sec, scene_w, H, anchor_x=0.58, anchor_y=0.48).convert("RGBA")
    mask = Image.new("L", (scene_w, 1))
    mpx = mask.load()
    fade_px = int(scene_w * 0.42)
    for x in range(scene_w):
        t = min(1.0, x / max(1, fade_px))
        mpx[x, 0] = int(255 * (t * t * (3.0 - 2.0 * t)))
    canvas.paste(scene, (W - scene_w, 0), mask.resize((scene_w, H)))

    # Subtle diagonal inset strip on the far right showcasing the electric railgun blast
    inset_w = int(W * 0.25)
    rail_crop = fit_cover(clean_rail, inset_w + int(110 * sx), H, anchor_x=0.50, anchor_y=0.52).convert("RGBA")
    in_mask_ss = Image.new("L", (W * SS, H * SS), 0)
    skew = int(120 * sx)
    rx0 = W - inset_w
    ImageDraw.Draw(in_mask_ss).polygon(
        [((rx0 + skew) * SS, 0), (W * SS, 0), (W * SS, H * SS), (rx0 * SS, H * SS)],
        fill=255,
    )
    in_mask = in_mask_ss.resize((W, H), Image.Resampling.LANCZOS)
    rail_full = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rail_full.paste(rail_crop, (rx0 - int(45 * sx), 0))
    canvas.paste(rail_full, (0, 0), in_mask)

    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # Bottom safe gradient so ModDB's profile bar sits cleanly (drawn BEFORE vertical bars!)
    bh = int(150 * sy)
    b_grad = Image.new("RGBA", (1, bh))
    bpx = b_grad.load()
    for y in range(bh):
        t = y / max(1, bh - 1)
        bpx[0, y] = (*pal["void"], int(215 * t * t))
    ov.paste(b_grad.resize((W, bh)), (0, H - bh))

    d = ImageDraw.Draw(ov)
    # Crisp cobalt diagonal divider between SECURITY & BOSS1 railgun
    d.line([(rx0 + skew, 0), (rx0, H)], fill=(*pal["cyan"], 185), width=max(2, round(4 * sx)))
    d.rectangle([0, 0, W, max(4, round(8 * sy))], fill=(*pal["violet"], 255))
    d.rectangle([0, 0, max(8, round(16 * sx)), H], fill=(*pal["blue"], 255))
    d.rectangle([0, int(112 * sy), max(8, round(16 * sx)), int(196 * sy)], fill=(*pal["orange"], 255))

    lx = int(88 * sx)
    f_eyebrow = fonts.get("mono_bold", max(11, round(21 * sy)))
    eyebrow = f"NATIVE PC RECREATION  ·  RELEASE {version}  ·  GPLv2"
    d.text((lx, int(116 * sy)), eyebrow, font=f_eyebrow, fill=(*pal["orange"], 255))

    f_id = fonts.get("menu", max(44, round(102 * sy)))
    d.text((lx, int(168 * sy) + 4), "Q2PSX-PC", font=f_id, fill=(*pal["void"], 230))
    d.text((lx, int(168 * sy)), "Q2PSX-PC", font=f_id, fill=(*pal["white"], 255))

    f_strap = fonts.get("advert", max(15, round(32 * sy)))
    d.text((lx + 2, int(306 * sy)), "QUAKE II FOR THE PLAYSTATION", font=f_strap, fill=(*pal["cyan"], 255))

    d.rectangle([lx, int(372 * sy), lx + int(540 * sx), int(375 * sy)], fill=(*pal["blue"], 220))
    d.rectangle([lx, int(372 * sy), lx + int(116 * sx), int(375 * sy)], fill=(*pal["orange"], 255))

    f_sub = fonts.get("bold", max(13, round(25 * sy)))
    d.text((lx, int(404 * sy)), "Hammerhead's 1999 PS1 Edition  ·  Widescreen  ·  4P Split-Screen", font=f_sub, fill=(*pal["white"], 240))
    f_meta = fonts.get("mono", max(11, round(21 * sy)))
    d.text((lx, int(450 * sy)), "Windows x64  ·  Linux x64  ·  macOS Apple Silicon  ·  Bring Your Own Disc", font=f_meta, fill=(*pal["steel"], 235))

    return Image.alpha_composite(canvas, ov).convert("RGB")


def build_moddb_profile_header(
    sec_im: Image.Image,
    rail_im: Image.Image,
    pal: dict[str, tuple[int, int, int]],
    size: tuple[int, int] = (950, 150),
) -> Image.Image:
    """Text-free 950x150 strip for ModDB's profile Header slot.

    ModDB overlays the mod title and the game emblem on the lower left of
    this image, so the left stays dark and the art sits on the right.
    Rendered at 2x and downsampled.
    """
    W, H = size[0] * 2, size[1] * 2
    canvas = vertical_gradient(W, H, pal["void"], pal["navy"]).convert("RGBA")

    clean_sec = crop_scene_without_hud(sec_im, 0.80)
    clean_rail = crop_scene_without_hud(rail_im, 0.80)

    scene_w = int(W * 0.78)
    scene = fit_cover(clean_sec, scene_w, H, anchor_x=0.55, anchor_y=0.62).convert("RGBA")
    mask = Image.new("L", (scene_w, 1))
    mpx = mask.load()
    fade_px = int(scene_w * 0.55)
    for x in range(scene_w):
        t = min(1.0, x / max(1, fade_px))
        mpx[x, 0] = int(255 * (t * t * (3.0 - 2.0 * t)))
    canvas.paste(scene, (W - scene_w, 0), mask.resize((scene_w, H)))

    inset_w = int(W * 0.22)
    skew = int(H * 0.30)
    rx0 = W - inset_w
    rail_crop = fit_cover(clean_rail, inset_w + skew, H, anchor_x=0.55, anchor_y=0.58).convert("RGBA")
    in_mask_ss = Image.new("L", (W * SS, H * SS), 0)
    ImageDraw.Draw(in_mask_ss).polygon(
        [((rx0 + skew) * SS, 0), (W * SS, 0), (W * SS, H * SS), (rx0 * SS, H * SS)],
        fill=255,
    )
    rail_full = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rail_full.paste(rail_crop, (rx0, 0))
    canvas.paste(rail_full, (0, 0), in_mask_ss.resize((W, H), Image.Resampling.LANCZOS))

    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # Darken the lower band where ModDB draws the title and its tab bar.
    bh = int(H * 0.55)
    b_grad = Image.new("RGBA", (1, bh))
    bpx = b_grad.load()
    for y in range(bh):
        t = y / max(1, bh - 1)
        bpx[0, y] = (*pal["void"], int(170 * t * t))
    ov.paste(b_grad.resize((W, bh)), (0, H - bh))
    d = ImageDraw.Draw(ov)
    d.line([(rx0 + skew, 0), (rx0, H)], fill=(*pal["cyan"], 185), width=4)
    d.rectangle([0, 0, W, 5], fill=(*pal["violet"], 255))

    out = Image.alpha_composite(canvas, ov).convert("RGB")
    return out.resize(size, Image.Resampling.LANCZOS)


def build_moddb_logo(
    sec_im: Image.Image,
    fonts: FontBank,
    pal: dict[str, tuple[int, int, int]],
    size: tuple[int, int] = (1440, 1080),
) -> Image.Image:
    """4:3 listing image for ModDB's Logo slot (1024x768 or larger).

    Shown as a thumbnail when browsing mods, so the type is large and the
    image carries no version number that would go stale.
    """
    W, H = size
    s = H / 1080.0
    clean_sec = crop_scene_without_hud(sec_im, 0.80)
    canvas = fit_cover(clean_sec, W, H, anchor_x=0.62, anchor_y=0.50).convert("RGBA")

    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # Left-to-right shade so the title sits on a calm field.
    lw = int(W * 0.80)
    l_grad = Image.new("RGBA", (lw, 1))
    lpx = l_grad.load()
    for x in range(lw):
        t = 1.0 - x / max(1, lw - 1)
        lpx[x, 0] = (*pal["void"], int(190 * (t * t * (3.0 - 2.0 * t))))
    ov.paste(l_grad.resize((lw, H)), (0, 0))
    # Bottom shade under the strapline.
    bh = int(H * 0.50)
    b_grad = Image.new("RGBA", (1, bh))
    bpx = b_grad.load()
    for y in range(bh):
        t = y / max(1, bh - 1)
        bpx[0, y] = (*pal["void"], int(200 * t * t))
    canvas = Image.alpha_composite(canvas, ov)

    ov2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ov2.paste(b_grad.resize((W, bh)), (0, H - bh))
    d = ImageDraw.Draw(ov2)
    d.rectangle([0, 0, W, max(6, round(10 * s))], fill=(*pal["violet"], 255))
    d.rectangle([0, 0, int(18 * s), H], fill=(*pal["blue"], 255))
    d.rectangle([0, int(620 * s), int(18 * s), int(720 * s)], fill=(*pal["orange"], 255))

    lx = int(84 * s)
    f_id = fonts.get("menu", round(132 * s))
    id_y = int(612 * s)
    d.text((lx, id_y + 5), "Q2PSX-PC", font=f_id, fill=(*pal["void"], 230))
    d.text((lx, id_y), "Q2PSX-PC", font=f_id, fill=(*pal["white"], 255))

    f_strap = fonts.get("advert", round(44 * s))
    d.text((lx + 3, int(790 * s)), "QUAKE II FOR THE PLAYSTATION", font=f_strap, fill=(*pal["cyan"], 255))
    d.text((lx + 3, int(852 * s)), "NATIVE ON MODERN PC", font=f_strap, fill=(*pal["orange"], 255))

    rule_y = int(940 * s)
    d.rectangle([lx, rule_y, lx + int(720 * s), rule_y + max(3, round(4 * s))], fill=(*pal["blue"], 225))
    d.rectangle([lx, rule_y, lx + int(140 * s), rule_y + max(3, round(4 * s))], fill=(*pal["orange"], 255))

    return Image.alpha_composite(canvas, ov2).convert("RGB")


def build_moddb_boxart(
    sec_im: Image.Image,
    fonts: FontBank,
    pal: dict[str, tuple[int, int, int]],
    version: str,
) -> Image.Image:
    """600x800 portrait ModDB profile cover echoing docs/DESIGN.md cover geometry."""
    W, H = 600, 800
    canvas = Image.new("RGBA", (W, H), (*pal["void"], 255))
    d = ImageDraw.Draw(canvas)

    # Top bar & project eyebrow
    d.rectangle([0, 0, W, 8], fill=(*pal["violet"], 255))
    f_top = fonts.get("mono_bold", 13)
    d.text((34, 24), "Q2PSX-PC  /  PLAYSTATION EDITION", font=f_top, fill=(*pal["cyan"], 255))
    d.text((34, 44), "NATIVE PC RECREATION  ·  GPLv2", font=fonts.get("mono", 12), fill=(*pal["steel"], 210))

    # Central dramatic SECURITY blue hall frame (HUD cropped out per docs/DESIGN.md cover)
    art_y0, art_h = 74, 344
    art = fit_cover(crop_scene_without_hud(sec_im, 0.78), W - 40, art_h, anchor_x=0.54, anchor_y=0.50).convert("RGBA")
    canvas.paste(art, (20, art_y0))
    d.rectangle([20, art_y0, W - 20, art_y0 + art_h], outline=(*pal["blue"], 210), width=2)

    # Violet horizontal band with bounded orange badge (signature DESIGN.md motif!)
    band_y0, band_h = art_y0 + art_h, 42
    d.rectangle([0, band_y0, W, band_y0 + band_h], fill=(*pal["violet"], 255))
    d.rectangle([34, band_y0, 240, band_y0 + band_h], fill=(*pal["orange"], 255))
    f_badge = fonts.get("mono_bold", 15)
    d.text((50, band_y0 + 12), f"RELEASE {version}", font=f_badge, fill=(*pal["ink"], 255))
    d.text((258, band_y0 + 12), "WINDOWS · LINUX · MACOS", font=fonts.get("mono_bold", 13), fill=(*pal["white"], 235))

    # Lower quiet deep field with bold typography
    f_id = fonts.get("menu", 62)
    d.text((34, 492), "Q2PSX-PC", font=f_id, fill=(*pal["white"], 255))

    f_sub = fonts.get("heading", 32)
    d.text((34, 576), "Quake II for the PlayStation", font=f_sub, fill=(*pal["cyan"], 255))

    f_adv = fonts.get("advert", 20)
    d.text((34, 628), "COOL LIGHT. SOLID FORM.", font=f_adv, fill=(*pal["orange"], 255))

    f_body = fonts.get("body", 16)
    d.text((34, 672), "Hammerhead's 1999 edition running natively on PC.", font=f_body, fill=(*pal["steel"], 240))
    d.text((34, 696), "Widescreen, 4-player split-screen, CRT & bloom.", font=f_body, fill=(*pal["steel"], 240))

    d.line([(34, 742), (W - 34, 742)], fill=(*pal["blue"], 180), width=1)
    d.text((34, 756), "NO GAME DATA INCLUDED  ·  BRING YOUR OWN PS1 DISC", font=fonts.get("mono", 12), fill=(*pal["steel"], 200))
    return canvas.convert("RGB")


def build_reddit_slide(
    index: int,
    total: int,
    eyebrow: str,
    headline: str,
    caption: str,
    visual: Image.Image,
    fonts: FontBank,
    pal: dict[str, tuple[int, int, int]],
    size: tuple[int, int] = (1600, 900),
) -> Image.Image:
    """Uniform 16:9 (1600x900) Reddit gallery slide with non-overlapping footer bar."""
    W, H = size
    footer_h = 128
    stage_h = H - footer_h
    canvas = vertical_gradient(W, H, pal["void"], pal["navy"]).convert("RGBA")

    # Place visual centered inside the upper stage with clean breathing margin
    pad_x, pad_y = 32, 20
    fitted = fit_contain(visual.convert("RGBA"), W - pad_x * 2, stage_h - pad_y * 2)
    vx = (W - fitted.width) // 2
    vy = (stage_h - fitted.height) // 2
    canvas.alpha_composite(fitted, (vx, vy))

    # Crisp dark footer band (never overlaps gameplay pixels)
    d = ImageDraw.Draw(canvas)
    d.rectangle([0, stage_h, W, H], fill=(*pal["void"], 246))
    d.rectangle([0, stage_h, W, stage_h + 3], fill=(*pal["blue"], 220))
    d.rectangle([0, stage_h, 196, stage_h + 3], fill=(*pal["orange"], 255))

    # Slide counter badge
    f_num = fonts.get("mono_bold", 22)
    d.text((44, stage_h + 22), f"{index:02d} / {total:02d}", font=f_num, fill=(*pal["orange"], 255))
    d.text((152, stage_h + 23), eyebrow.upper(), font=fonts.get("mono_bold", 19), fill=(*pal["cyan"], 255))

    # Headline & subcaption
    d.text((44, stage_h + 56), headline, font=fonts.get("bold", 28), fill=(*pal["white"], 255))
    d.text((44, stage_h + 91), caption, font=fonts.get("body", 19), fill=(*pal["steel"], 240))

    # Subtle project tag bottom-right
    f_id = fonts.get("menu", 24)
    id_txt = "Q2PSX-PC"
    ib = d.textbbox((0, 0), id_txt, font=f_id)
    d.text((W - 44 - (ib[2] - ib[0]), stage_h + 52), id_txt, font=f_id, fill=(*pal["steel"], 185))
    return canvas.convert("RGB")


def build_discord_mosaic(
    tiles: list[tuple[str, Image.Image]],
    fonts: FontBank,
    pal: dict[str, tuple[int, int, int]],
    version: str,
) -> Image.Image:
    """Single-attachment 1600x900 2x2 showcase mosaic tailored for Discord channels."""
    W, H = 1600, 900
    top_h = 84
    gap = 12
    canvas = Image.new("RGBA", (W, H), (*pal["void"], 255))
    d = ImageDraw.Draw(canvas)

    # Compact masthead bar
    d.rectangle([0, 0, W, top_h], fill=(*pal["navy"], 255))
    d.rectangle([0, 0, W, 6], fill=(*pal["violet"], 255))
    d.rectangle([0, top_h - 3, W, top_h], fill=(*pal["blue"], 220))
    d.rectangle([0, top_h - 3, 280, top_h], fill=(*pal["orange"], 255))

    f_id = fonts.get("menu", 34)
    id_txt = "Q2PSX-PC"
    ib = d.textbbox((0, 0), id_txt, font=f_id)
    id_w = ib[2] - ib[0]
    d.text((30, 22), id_txt, font=f_id, fill=(*pal["white"], 255))

    strap_x = 30 + id_w + 26
    d.rectangle([strap_x - 14, 24, strap_x - 12, 60], fill=(*pal["blue"], 215))
    d.text((strap_x, 30), "PLAYSTATION EDITION  /  NATIVE ON PC", font=fonts.get("advert", 20), fill=(*pal["cyan"], 255))

    rt = f"v{version}  ·  WINDOWS / LINUX / MACOS"
    f_rt = fonts.get("mono_bold", 17)
    rb = d.textbbox((0, 0), rt, font=f_rt)
    d.text((W - 30 - (rb[2] - rb[0]), 33), rt, font=f_rt, fill=(*pal["orange"], 255))

    grid_y = top_h + gap
    tw = (W - gap * 3) // 2
    th = (H - grid_y - gap * 2) // 2

    for idx, (label, im) in enumerate(tiles[:4]):
        col, row = idx % 2, idx // 2
        x = gap + col * (tw + gap)
        y = grid_y + row * (th + gap)
        crop = fit_cover(im, tw, th, 0.5, 0.48).convert("RGBA")
        canvas.paste(crop, (x, y))
        d.rectangle([x, y, x + tw - 1, y + th - 1], outline=(*pal["blue"], 195), width=2)
        draw_corner_pill(canvas, x + 16, y + 14, label, fonts, pal, pal["orange"] if idx in (1, 3) else pal["cyan"], font_size=18)

    return canvas.convert("RGB")


def build_contact_sheet(items: list[tuple[str, Path]], fonts: FontBank, pal: dict[str, tuple[int, int, int]], version: str) -> Image.Image:
    """Overview visual index sheet of all generated promo graphics."""
    cols = 3
    cw, ch = 560, 360
    pad = 24
    head_h = 104
    rows = math.ceil(len(items) / cols)
    W = cols * cw + (cols + 1) * pad
    H = head_h + rows * ch + (rows + 1) * pad

    sheet = Image.new("RGB", (W, H), pal["void"])
    d = ImageDraw.Draw(sheet)
    d.rectangle([0, 0, W, head_h], fill=pal["navy"])
    d.rectangle([0, 0, W, 6], fill=pal["violet"])
    d.rectangle([0, head_h - 3, W, head_h], fill=pal["blue"])
    d.text((pad, 20), "Q2PSX-PC  /  PROMO VISUAL KIT", font=fonts.get("menu", 38), fill=pal["white"])
    d.text((pad, 68), f"Curated launch & v{version} assets for Reddit, Discord & ModDB — generated from headless {version} captures", font=fonts.get("body", 17), fill=pal["steel"])

    f_lbl = fonts.get("mono_bold", 15)
    f_dim = fonts.get("mono", 13)
    for i, (rel, path) in enumerate(items):
        col, row = i % cols, i // cols
        x0 = pad + col * (cw + pad)
        y0 = head_h + pad + row * (ch + pad)
        d.rectangle([x0, y0, x0 + cw, y0 + ch], fill=pal["panel"], outline=pal["blue"], width=1)
        im = Image.open(path)
        ow, oh = im.size
        # Checkerboard subtle backdrop for transparent PNGs
        thumb = fit_contain(im.convert("RGBA"), cw - 20, ch - 62)
        tx = x0 + (cw - thumb.width) // 2
        ty = y0 + 12 + (ch - 62 - thumb.height) // 2
        box = Image.new("RGBA", thumb.size, (*pal["void"], 255))
        box.alpha_composite(thumb)
        sheet.paste(box.convert("RGB"), (tx, ty))
        d.text((x0 + 12, y0 + ch - 44), rel, font=f_lbl, fill=pal["cyan"])
        d.text((x0 + 12, y0 + ch - 23), f"{ow}x{oh}  ({path.stat().st_size // 1024} KB)", font=f_dim, fill=pal["steel"])
    return sheet


# ---------------------------------------------------------------------------
# Main pipeline
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--capture", action="store_true", help="Run fresh --headless captures via .install/q2psx.exe")
    parser.add_argument("--exe", type=Path, default=DEFAULT_EXE, help="Path to q2psx.exe")
    parser.add_argument("--disc", type=Path, default=DEFAULT_DISC, help="Path to PS1 disc CUE/BIN")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Output directory (gitignored)")
    parser.add_argument("--brand-fonts", type=Path, default=BRAND_FONTS_DIR, help="Directory holding Q2PSX TTF fonts")
    args = parser.parse_args(argv)

    pal = load_palette()
    version = load_version()
    fonts = FontBank(args.brand_fonts)

    for sub in ("captures", "brand", "framed", "reddit", "discord", "moddb"):
        (args.out / sub).mkdir(parents=True, exist_ok=True)

    capture_records = []
    if args.capture:
        print(f"Capturing fresh {version} headless frames from {args.exe} ...")
        capture_records = run_captures(args.exe, args.disc, args.out)
    else:
        cap_dir = args.out / "captures"
        for job in CAPTURE_JOBS:
            p = cap_dir / f"{job['id']}.png"
            if not p.is_file():
                raise FileNotFoundError(f"Missing capture {p}. Re-run with --capture.")
            im = Image.open(p)
            capture_records.append({
                "id": job["id"],
                "file": f"captures/{job['id']}.png",
                "map": job["map"],
                "frames": job["frames"],
                "caption": job["caption"],
                "dimensions": list(im.size),
                "sha256": sha256_file(p),
            })

    def cap(name: str) -> Image.Image:
        return Image.open(args.out / "captures" / f"{name}.png").convert("RGB")

    sec_wide = cap("security_wide_clean")
    sec_wide_crt = cap("security_wide_crt_bloom")
    sec_43 = cap("security_43_clean")
    sec_43_crt = cap("security_43_crt_bloom")
    boss1_rail = cap("boss1_rail_wide")
    split4 = cap("split4_matrix5_wide")
    flare_clean = cap("base1_flare_clean")
    flare_crt = cap("base1_flare_crt_bloom")
    matrix5_sky = cap("matrix5_sky_wide")
    mission_im = cap("mission_base0_wide")
    front_im = cap("front_title_clean")
    launcher_im = cap("launcher_clean")

    outputs: list[tuple[str, Path, str]] = []

    def save(rel: str, im: Image.Image, role: str) -> Path:
        dest = args.out / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        im.save(dest, optimize=True)
        outputs.append((rel, dest, role))
        print(f"  wrote    {rel:48s} {im.size[0]}x{im.size[1]}")
        return dest

    print("Composing brand, ModDB, framed, Reddit, and Discord assets ...")

    # 1. Brand assets
    save("brand/q2psx_banner_transparent.png", build_transparent_banner(fonts, pal), "Transparent header banner (README / ModDB / forum)")
    save("brand/q2psx_avatar_square.png", build_square_avatar(sec_wide, fonts, pal), "Square icon / ModDB avatar / Discord icon")
    hero_1080 = build_hero_16x9(sec_wide, fonts, pal, version, (1920, 1080))
    save("brand/q2psx_hero_1920x1080.png", hero_1080, "Flagship 16:9 presentation cover / hero artwork")
    social_card = build_social_card_1200x630(sec_wide, fonts, pal, version)
    save("brand/q2psx_social_card_1200x630.png", social_card, "Recomposed 1200x630 social / link preview card")

    # 2. ModDB profile & news kit
    moddb_hdr_2x = build_moddb_header(sec_wide, boss1_rail, fonts, pal, version, (1920, 756))
    save("moddb/q2psx_moddb_header_1920x756.png", moddb_hdr_2x, "ModDB profile header (HiDPI 2x)")
    save("moddb/q2psx_moddb_header_940x370.png", moddb_hdr_2x.resize((940, 370), Image.Resampling.LANCZOS), "ModDB profile header (exact 940x370)")
    save("moddb/q2psx_moddb_boxart_600x800.png", build_moddb_boxart(sec_wide, fonts, pal, version), "ModDB profile boxart / portrait cover")
    save("moddb/q2psx_moddb_news_thumb_1200x630.png", social_card, "ModDB news article thumbnail")
    # The slots ModDB's Add Mod form actually asks for: Logo (4:3, 1024x768 or
    # larger), Header (950x150, text-free) and Icon (square, 1 MB max).
    save("moddb/q2psx_moddb_logo_1440x1080.png", build_moddb_logo(sec_wide, fonts, pal), "ModDB Logo slot (4:3 listing image)")
    save("moddb/q2psx_moddb_profile_header_950x150.png", build_moddb_profile_header(sec_wide, boss1_rail, pal), "ModDB Header slot (950x150, text-free)")
    save("moddb/q2psx_moddb_icon_256.png", build_square_avatar(sec_wide, fonts, pal).resize((256, 256), Image.Resampling.LANCZOS), "ModDB Icon slot (256x256)")

    # 3. OpenQ4-style instrument-plate framed screenshots (transparent RGBA)
    framed_sec = frame_instrument_plate(sec_wide, pal)
    framed_rail = frame_instrument_plate(boss1_rail, pal)
    framed_split4 = frame_instrument_plate(split4, pal)
    framed_flare = frame_instrument_plate(flare_clean, pal)
    framed_sky = frame_instrument_plate(matrix5_sky, pal)
    framed_mission = frame_instrument_plate(mission_im, pal)

    crt_pair = build_side_by_side(
        sec_43, sec_43_crt,
        "CLEAN 15-BIT SOFTWARE", "OPTIONAL CRT + SCENE BLOOM",
        fonts, pal, panel_height=600,
    )
    framed_crt = frame_instrument_plate(crt_pair, pal)

    aspect_pair = build_side_by_side(
        sec_43, sec_wide,
        "CLASSIC 4:3 CONSOLE", "AUTO WIDESCREEN FOV",
        fonts, pal, panel_height=520,
    )
    framed_aspect = frame_instrument_plate(aspect_pair, pal)

    rail_flare_pair = build_side_by_side(
        boss1_rail, flare_crt,
        "BOSS1 · RAILGUN DISCHARGE", "BASE1 · NATIVE PS1 LENS FLARE + CRT",
        fonts, pal, panel_height=480,
    )
    framed_rail_flare = frame_instrument_plate(rail_flare_pair, pal)

    ui_pair = build_side_by_side(
        launcher_im, front_im,
        "BUILT-IN DISC SELECTOR", "PLAYSTATION TITLE FRONT END",
        fonts, pal, panel_height=540, header_bar=True,
    )
    framed_ui = frame_instrument_plate(ui_pair, pal)

    save("framed/q2psx_framed_security_wide.png", framed_sec, "Framed widescreen SECURITY gameplay")
    save("framed/q2psx_framed_boss1_railgun.png", framed_rail, "Framed BOSS1 railgun action shot")
    save("framed/q2psx_framed_splitscreen_4p.png", framed_split4, "Framed 4-player local split-screen")
    save("framed/q2psx_framed_base1_flare.png", framed_flare, "Framed BASE1 native source-linked lens flare")
    save("framed/q2psx_framed_matrix5_sky.png", framed_sky, "Framed MATRIX5 violet PlayStation sky")
    save("framed/q2psx_framed_mission_panel.png", framed_mission, "Framed BASE0 mission computer panel")
    save("framed/q2psx_framed_crt_bloom_compare.png", framed_crt, "Framed clean vs CRT + bloom comparison")
    save("framed/q2psx_framed_aspect_compare.png", framed_aspect, "Framed 4:3 vs auto-widescreen comparison")
    save("framed/q2psx_framed_launcher_and_title.png", framed_ui, "Framed disc selector + PS1 title menu")

    # 4. Curated uniform 16:9 (1600x900) Reddit gallery sequence
    save("reddit/01_q2psx_hero_launch.png", build_hero_16x9(sec_wide, fonts, pal, version, (1600, 900)), "Reddit gallery slide 1 — hero launch cover")
    save(
        "reddit/02_q2psx_widescreen_atmosphere.png",
        build_reddit_slide(
            2, 6,
            "Native Widescreen · 15-Bit Software Renderer",
            "Hammerhead's 1999 PlayStation edition, expanded to your window",
            "SECURITY (SLES-01534) — auto-expanded FOV with authentic RGB555 affine rendering and fitted HUD",
            framed_sec, fonts, pal,
        ),
        "Reddit gallery slide 2 — widescreen atmosphere",
    )
    save(
        "reddit/03_q2psx_crt_bloom_compare.png",
        build_reddit_slide(
            3, 6,
            "Optional Presentation · Both Off By Default",
            "Clean 15-bit software output or switchable CRT + scene-only bloom",
            "Matched SECURITY 4:3 frame — CRT scanlines, phosphor grille and bloom stay off the HUD text",
            framed_crt, fonts, pal,
        ),
        "Reddit gallery slide 3 — CRT & bloom comparison",
    )
    save(
        "reddit/04_q2psx_four_player_splitscreen.png",
        build_reddit_slide(
            4, 6,
            "Local Multiplayer · 2 to 4 Players",
            "PlayStation split-screen Deathmatch, Team Deathmatch & Versus",
            "MATRIX5 4-player arena — keyboard/mouse + gamepads, per-player pause ownership & controller profiles",
            framed_split4, fonts, pal,
        ),
        "Reddit gallery slide 4 — 4-player split-screen",
    )
    save(
        "reddit/05_q2psx_weapons_and_flares.png",
        build_reddit_slide(
            5, 6,
            f"Disassembly-Driven Reconstruction · v{version}",
            "Console-accurate weapons, native PS1 lens flares & tick-accurate demos",
            "BOSS1 electric railgun spiral & BASE1 source-linked lens flare — verified against PAL & US executables",
            framed_rail_flare, fonts, pal,
        ),
        "Reddit gallery slide 5 — weapons & native flares",
    )
    save(
        "reddit/06_q2psx_launcher_and_title.png",
        build_reddit_slide(
            6, 6,
            "Bring Your Own Disc · Windows, Linux & macOS",
            "Built-in disc selector for PAL (SLES-01534) & USA (SLUS-00757)",
            "Point Q2PSX-PC at your own CUE/BIN image or CD — full campaign, STX movies, XA music & saves",
            framed_ui, fonts, pal,
        ),
        "Reddit gallery slide 6 — launcher & quick start",
    )

    # 5. Discord showcase pack
    save("discord/q2psx_discord_embed_card.png", social_card, "Discord announcement embed image (1200x630)")
    mosaic = build_discord_mosaic(
        [
            ("WIDESCREEN 15-BIT · SECURITY", sec_wide),
            ("OPTIONAL CRT + SCENE BLOOM", sec_wide_crt),
            ("4-PLAYER LOCAL SPLIT-SCREEN", split4),
            ("RAILGUN & NATIVE FX · BOSS1", boss1_rail),
        ],
        fonts, pal, version,
    )
    save("discord/q2psx_discord_4shot_mosaic.png", mosaic, "Discord single-attachment 2x2 showcase mosaic")

    # 6. Contact sheet
    sheet_items = [(rel, dest) for rel, dest, _ in outputs if not rel.startswith("moddb/q2psx_moddb_header_940") and not rel.startswith("moddb/q2psx_moddb_news_thumb") and not rel.startswith("discord/q2psx_discord_embed")]
    sheet = build_contact_sheet(sheet_items, fonts, pal, version)
    sheet_path = args.out / "q2psx_promo_contact_sheet.png"
    sheet.save(sheet_path, optimize=True)
    print(f"  wrote    {'q2psx_promo_contact_sheet.png':48s} {sheet.size[0]}x{sheet.size[1]}")

    # 7. Provenance manifest
    git_rev = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    manifest = {
        "project": "Q2PSX-PC",
        "version": version,
        "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "git_commit": git_rev,
        "disc_serial": "SLES-01534",
        "method": "Deterministic --headless client captures composed with docs/design/tokens.json and local Q2PSX display fonts.",
        "captures": capture_records,
        "outputs": [
            {
                "file": rel,
                "role": role,
                "dimensions": list(Image.open(dest).size),
                "bytes": dest.stat().st_size,
                "sha256": sha256_file(dest),
            }
            for rel, dest, role in outputs
        ],
    }
    (args.out / "promo-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"\nPromo kit complete: {len(outputs)} composed assets + {len(capture_records)} fresh captures in {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
