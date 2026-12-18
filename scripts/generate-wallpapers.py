#!/usr/bin/env python3
"""Generate all 23 native 2880x1800 (16:10) WebP wallpapers for
"Imperial Trooper — Weathered Plastoid" (`imperial-trooper`) Omarchy 4.6+ light-mode theme.

Architecture:
  - Strict aspect-ratio containment: zero stretching, squishing, or cropping of
    any source photograph or original artwork.
  - Plastoid Off-White (#e9e8e4) light-mode technical plate canvas with faint
    architectural drafting grid lines and subtle matte plastoid micro-grain,
    smoothly settling to exact #e9e8e4 along the outer 48px perimeter for
    seamless multi-monitor edge extension (16:9, 21:9, 32:9, portrait) via
    scripts/adapt-wallpapers.sh.
  - Double hairline borders in Visor Carbon (#1c1d20) and Gunmetal Grey (#52565c)
    with crisp tactical corner brackets and restrained Tactical Crimson (#b8292f)
    registration pips.
  - 17 Offset Weathered Plastoid Plates (it_01..17, Odd = Art Left, Even = Art Right)
    covering all 5 original TECHAERIS artworks + 12 curated wallpapers.
  - 6 Full-Width Centered Showcase Variants (it_18..23) for landscape hero shots.
  - Output: crisp WebP (-quality 82, stripped EXIF/ICC metadata) plus optional
    README preview thumbnails and hero banner in assets/.

Usage:
  uv run --with pillow --with numpy python3 scripts/generate-wallpapers.py \
      --source-dir ./source-art \
      --output-dir backgrounds \
      --assets-dir assets
"""

from __future__ import annotations

import argparse
import concurrent.futures
import io
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

WIDTH = 2880
HEIGHT = 1800
WEBP_QUALITY = 82

# Weathered Plastoid Light-Mode Palette
PLASTOID_WHITE = (233, 232, 228)     # #e9e8e4 — Canvas base & outer margin
WEATHERED_ASH = (220, 218, 212)      # #dcdad4 — Secondary surface / recessed card
SCUFFED_STEEL = (207, 205, 198)      # #cfcdc6 — Selection / drafting accent
ARMOR_SEAM = (200, 198, 192)         # #c8c6c0 — Raised surface / grid line
VISOR_BLACK = (20, 21, 23)           # #141517 — Primary foreground
DEEP_OBSIDIAN = (10, 10, 11)         # #0a0a0b — Bright foreground / crisp dark
BORDER_CARBON = (28, 29, 32)         # #1c1d20 — Primary double-hairline border
MATTE_CARBON = (63, 66, 71)          # #3f4247 — Secondary dark accent
GUNMETAL_GREY = (82, 86, 92)         # #52565c — Muted / secondary hairline border
STEEL_GREY = (108, 112, 117)         # #6c7075 — Tertiary telemetry label
BRUSHED_ALLOY = (138, 141, 148)      # #8a8d94 — Subtle drafting ticks
TACTICAL_CRIMSON = (184, 41, 47)     # #b8292f — Primary restrained accent
BRIGHT_CRIMSON = (214, 54, 60)       # #d6363c — Specular crimson pip

HEX_BG = "#e9e8e4"
HEX_SURFACE = "#dcdad4"
HEX_SEAM = "#c8c6c0"
HEX_FG = "#141517"
HEX_OBSIDIAN = "#0a0a0b"
HEX_BORDER = "#1c1d20"
HEX_CARBON = "#3f4247"
HEX_MUTED = "#52565c"
HEX_STEEL = "#6c7075"
HEX_ALLOY = "#8a8d94"
HEX_CRIMSON = "#b8292f"
HEX_BRIGHT_CRIMSON = "#d6363c"

TITLE_LINE_1 = "IMPERIAL"
TITLE_LINE_2 = "TROOPER"
TITLE_SINGLE = "IMPERIAL TROOPER"
SUBTITLE_TEXT = "WEATHERED PLASTOID • TK-421 SPEC"
BUILT_BY_TEXT = "built by TECHAERIS"


@dataclass(frozen=True)
class PlateSpec:
    plate_num: int
    slug: str
    filename: str
    layout: str  # "offset_left", "offset_right", "showcase"
    stage_label: str
    sector_code: str
    is_original: bool


PLATES: list[PlateSpec] = [
    # --- 17 Offset Weathered Plastoid Technical Plates (Odd = Art Left, Even = Art Right) ---
    PlateSpec(1,  "plastoid_corridor_left",    "wp_2.jpg",                                                  "offset_left",  "CORRIDOR GARRISON",       "ORIG // TK-01", True),
    PlateSpec(2,  "weathered_helmet_right",    "wp_3.jpg",                                                  "offset_right", "MK-IV PLASTOID HELM",     "ORIG // TK-02", True),
    PlateSpec(3,  "hangar_bay_sentinel_left",  "wp_4.jpg",                                                  "offset_left",  "HANGAR BAY SENTINEL",     "ORIG // TK-03", True),
    PlateSpec(4,  "tactical_profile_right",    "wp_5.jpg",                                                  "offset_right", "ARMOR PROFILE SPEC",      "ORIG // TK-04", True),
    PlateSpec(5,  "citadel_deck_watch_left",   "wp_6.jpg",                                                  "offset_left",  "CITADEL DECK WATCH",      "ORIG // TK-05", True),
    PlateSpec(6,  "legion_mosaic_right",       "star-wars-3840x2160-22739.jpg",                             "offset_right", "IMPERIAL LEGION MOSAIC",  "SEC-06 // 4K",  False),
    PlateSpec(7,  "battle_worn_501st_left",    "458099-2560x1440-desktop-hd-stormtrooper-wallpaper-photo.jpg","offset_left","BATTLE-SCARRED GARRISON", "SEC-07 // QHD", False),
    PlateSpec(8,  "nebula_visor_drift_right",  "458211-3840x2160-desktop-4k-stormtrooper-background.jpg",   "offset_right", "VAPOR DRIFT VISOR",       "SEC-08 // 4K",  False),
    PlateSpec(9,  "crimson_breach_left",       "458213-3840x2160-desktop-4k-stormtrooper-background-photo.jpg","offset_left","CRIMSON BREACH HELM",    "SEC-09 // 4K",  False),
    PlateSpec(10, "dune_assault_right",        "458239-3840x2160-desktop-4k-stormtrooper-background-photo.jpg","offset_right","OUTPOST DESERT ASSAULT","SEC-10 // 4K",  False),
    PlateSpec(11, "gloss_platoon_left",        "458307-3840x2160-desktop-4k-stormtrooper-background-photo.jpg","offset_left","INSPECTION FORMATION",   "SEC-11 // 4K",  False),
    PlateSpec(12, "orbital_recon_right",       "wp1854107-stormtrooper-star-wars-wallpapers.jpg",           "offset_right", "ORBITAL RECON PATROL",    "SEC-12 // 4K",  False),
    PlateSpec(13, "ridge_scout_left",          "wp1883025-stormtrooper-star-wars-wallpapers.jpg",           "offset_left",  "FOREST RIDGE SCOUT",      "SEC-13 // HD",  False),
    PlateSpec(14, "sandstorm_vanguard_right",  "wp1914162-stormtrooper-star-wars-wallpapers.jpg",           "offset_right", "SANDSTORM VANGUARD",      "SEC-14 // HD",  False),
    PlateSpec(15, "ember_shatter_left",        "wp1914179-stormtrooper-star-wars-wallpapers.jpg",           "offset_left",  "THERMAL BREACH SHATTER",  "SEC-15 // 4K",  False),
    PlateSpec(16, "shadow_commando_right",     "wp1914187-stormtrooper-star-wars-wallpapers.jpg",           "offset_right", "SHADOW SPEC COMMANDO",    "SEC-16 // 16:10",False),
    PlateSpec(17, "stencil_monochrome_left",   "wp1914205-stormtrooper-star-wars-wallpapers.jpg",           "offset_left",  "MONOCHROME STENCIL",      "SEC-17 // 16:10",False),

    # --- 6 Full-Width Centered Showcase Variants (Landscape Hero Shots) ---
    PlateSpec(18, "showcase_plastoid_corridor",  "wp_2.jpg",                        "showcase", "CORRIDOR GARRISON",      "ORIG // SHOWCASE", True),
    PlateSpec(19, "showcase_weathered_helmet",   "wp_3.jpg",                        "showcase", "MK-IV PLASTOID HELM",    "ORIG // SHOWCASE", True),
    PlateSpec(20, "showcase_hangar_bay_sentinel","wp_4.jpg",                        "showcase", "HANGAR BAY SENTINEL",    "ORIG // SHOWCASE", True),
    PlateSpec(21, "showcase_tactical_profile",   "wp_5.jpg",                        "showcase", "ARMOR PROFILE SPEC",     "ORIG // SHOWCASE", True),
    PlateSpec(22, "showcase_citadel_deck_watch", "wp_6.jpg",                        "showcase", "CITADEL DECK WATCH",     "ORIG // SHOWCASE", True),
    PlateSpec(23, "showcase_legion_mosaic",      "star-wars-3840x2160-22739.jpg",   "showcase", "IMPERIAL LEGION MOSAIC", "HERO // SHOWCASE", False),
]


def resolve_font_path(candidates: list[str], fallback_pattern: str) -> str:
    for name in candidates:
        try:
            out = subprocess.check_output(
                ["fc-match", "-f", "%{file}\n%{family}", name],
                text=True,
                stderr=subprocess.DEVNULL,
            ).strip().splitlines()
            if len(out) >= 2 and Path(out[0]).is_file():
                base = name.split(":")[0].lower()
                if base in out[1].lower():
                    return out[0]
        except Exception:
            continue
    out = subprocess.check_output(
        ["fc-match", "-f", "%{file}", fallback_pattern],
        text=True,
        stderr=subprocess.DEVNULL,
    ).strip()
    if out and Path(out).is_file():
        return out
    raise RuntimeError(f"Could not resolve font for {candidates}")


class FontBank:
    def __init__(self) -> None:
        self.display_bold = resolve_font_path(
            [
                "JetBrainsMono Nerd Font:style=ExtraBold",
                "JetBrainsMono Nerd Font:style=Bold",
                "Adwaita Mono:weight=bold",
                "DejaVu Sans Mono:style=Bold",
                "Liberation Mono:style=Bold",
            ],
            "monospace:bold",
        )
        self.sub_sans = resolve_font_path(
            [
                "JetBrainsMono Nerd Font:style=SemiBold",
                "JetBrainsMono Nerd Font:style=Medium",
                "Adwaita Sans:weight=medium",
                "Liberation Sans:style=Bold",
            ],
            "sans:bold",
        )
        self.mono_med = resolve_font_path(
            [
                "JetBrainsMono Nerd Font:style=Regular",
                "Adwaita Mono:weight=regular",
                "Liberation Mono",
            ],
            "monospace",
        )
        self.mono_bold = resolve_font_path(
            [
                "JetBrainsMono Nerd Font:style=Bold",
                "Adwaita Mono:weight=bold",
                "Liberation Mono:style=Bold",
            ],
            "monospace:bold",
        )
        self._cache: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}

    def get(self, kind: str, size: int) -> ImageFont.FreeTypeFont:
        key = (kind, size)
        if key not in self._cache:
            self._cache[key] = ImageFont.truetype(getattr(self, kind), size)
        return self._cache[key]


def measure_tracked(font: ImageFont.FreeTypeFont, text: str, tracking: float) -> tuple[float, float]:
    if not text:
        return 0.0, 0.0
    total_w = 0.0
    max_h = 0.0
    for i, ch in enumerate(text):
        bbox = font.getbbox(ch)
        total_w += font.getlength(ch) + (tracking if i < len(text) - 1 else 0.0)
        max_h = max(max_h, bbox[3] - bbox[1])
    return total_w, max_h


def draw_tracked_text(
    draw: ImageDraw.ImageDraw,
    pos: tuple[float, float],
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: tuple[int, ...],
    tracking: float = 0.0,
    align: str = "left",
) -> float:
    total_w, _ = measure_tracked(font, text, tracking)
    x, y = pos
    if align == "center":
        x -= total_w / 2.0
    elif align == "right":
        x -= total_w
    cur_x = x
    for i, ch in enumerate(text):
        draw.text((cur_x, y), ch, font=font, fill=fill)
        cur_x += font.getlength(ch) + (tracking if i < len(text) - 1 else 0.0)
    return total_w


def render_svg_image(svg_markup: str, width: int, height: int) -> Image.Image:
    proc = subprocess.run(
        ["rsvg-convert", "-w", str(width), "-h", str(height)],
        input=svg_markup.encode("utf-8"),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    )
    return Image.open(io.BytesIO(proc.stdout)).convert("RGBA")


# ---------------------------------------------------------------------------
# 1. Weathered Plastoid (#e9e8e4) Technical Drafting Canvas
# ---------------------------------------------------------------------------

def make_plastoid_canvas(seed: int, layout: str, width: int = WIDTH, height: int = HEIGHT) -> Image.Image:
    """Create a Weathered Plastoid (#e9e8e4) light-mode technical drafting canvas
    with faint architectural grid lines and ultra-fine matte plastoid grain.

    Outer 48px perimeter settles cleanly to exact #e9e8e4 so multi-monitor edge
    extension (16:9, 21:9, 32:9, portrait) via scripts/adapt-wallpapers.sh is
    100% seamless and borderless.
    """
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:height, 0:width].astype(np.float32)

    # Exact #e9e8e4 outer 48px perimeter fade
    edge_x = np.minimum(xx, width - 1 - xx)
    edge_y = np.minimum(yy, height - 1 - yy)
    # 0.0 for <= 48px from edge, smoothly ramps to 1.0 between 48px and 110px
    edge_mask = np.clip((np.minimum(edge_x, edge_y) - 48.0) / 62.0, 0.0, 1.0)

    # Subtle matte studio tonal lift behind artwork & gentle peripheral falloff
    cx = 0.34 if layout == "offset_left" else (0.66 if layout == "offset_right" else 0.50)
    cy = 0.49 if layout != "showcase" else 0.44
    nx = (xx / width) - cx
    ny = (yy / height) - cy
    dist = np.sqrt((nx * 1.05) ** 2 + (ny * 1.2) ** 2)
    soft_highlight = (np.clip(1.0 - dist / 0.85, 0.0, 1.0) ** 2.0) * edge_mask

    # Gentle warm-ash studio vignette inside border (keeps light-mode airy & clean)
    dist_center = np.sqrt(((xx / width) - 0.5) ** 2 + ((yy / height) - 0.5) ** 2)
    vignette = np.clip((dist_center - 0.36) / 0.45, 0.0, 1.0) * edge_mask

    # Faint architectural drafting grid (72px major grid, 24px minor hairlines)
    gx_maj = ((xx.astype(np.int32) % 72) == 0).astype(np.float32)
    gy_maj = ((yy.astype(np.int32) % 72) == 0).astype(np.float32)
    major_grid = np.maximum(gx_maj, gy_maj) * edge_mask

    gx_min = ((xx.astype(np.int32) % 24) == 0).astype(np.float32)
    gy_min = ((yy.astype(np.int32) % 24) == 0).astype(np.float32)
    minor_grid = np.maximum(gx_min, gy_min) * (1.0 - major_grid) * edge_mask

    # Subtle matte plastoid composite micro-grain
    grain = rng.normal(0.0, 1.05, size=(height, width)).astype(np.float32) * edge_mask

    r = PLASTOID_WHITE[0] + soft_highlight * 3.0 - vignette * 5.0 - major_grid * 9.5 - minor_grid * 3.0 + grain
    g = PLASTOID_WHITE[1] + soft_highlight * 2.8 - vignette * 5.2 - major_grid * 9.8 - minor_grid * 3.1 + grain
    b = PLASTOID_WHITE[2] + soft_highlight * 2.4 - vignette * 5.6 - major_grid * 10.2 - minor_grid * 3.2 + grain

    arr = np.stack([np.clip(r, 0, 255), np.clip(g, 0, 255), np.clip(b, 0, 255)], axis=-1).astype(np.uint8)
    # Guarantee exact #e9e8e4 on outer 48px border
    arr[:48, :, :] = PLASTOID_WHITE
    arr[-48:, :, :] = PLASTOID_WHITE
    arr[:, :48, :] = PLASTOID_WHITE
    arr[:, -48:, :] = PLASTOID_WHITE
    return Image.fromarray(arr, mode="RGB").convert("RGBA")


# ---------------------------------------------------------------------------
# 2. Vector Crest, Telemetry Strip & Tactical Brackets
# ---------------------------------------------------------------------------

def build_imperial_crest_svg(size: int = 340) -> str:
    """Crisp geometric Imperial-style tactical stencil crest (6-spoke radial cog
    & octagonal reticle) in Visor Black, Matte Carbon, Gunmetal Grey & Tactical Crimson.
    """
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 320 320">
  <!-- Outer chamfered technical octagon -->
  <polygon points="98,20 222,20 300,98 300,222 222,300 98,300 20,222 20,98"
           fill="{HEX_SURFACE}" fill-opacity="0.72" stroke="{HEX_BORDER}" stroke-width="2.6"/>
  <polygon points="104,31 216,31 289,104 289,216 216,289 104,289 31,216 31,104"
           fill="none" stroke="{HEX_MUTED}" stroke-width="1.2" stroke-dasharray="6 4"/>
  <!-- Corner registration ticks -->
  <path d="M 160 8 L 160 28 M 160 292 L 160 312 M 8 160 L 28 160 M 292 160 L 312 160"
        stroke="{HEX_CRIMSON}" stroke-width="2.2" stroke-linecap="square"/>
  <!-- Outer tactical ring -->
  <circle cx="160" cy="160" r="102" fill="none" stroke="{HEX_FG}" stroke-width="4.5"/>
  <circle cx="160" cy="160" r="88" fill="none" stroke="{HEX_MUTED}" stroke-width="1.3"/>
  <!-- 6-spoke Imperial tactical stencil geometry -->
  <g transform="translate(160 160)">
    <g fill="{HEX_FG}">
      <polygon points="-11,-84 11,-84 7,-34 -7,-34" transform="rotate(0)"/>
      <polygon points="-11,-84 11,-84 7,-34 -7,-34" transform="rotate(60)"/>
      <polygon points="-11,-84 11,-84 7,-34 -7,-34" transform="rotate(120)"/>
      <polygon points="-11,-84 11,-84 7,-34 -7,-34" transform="rotate(180)"/>
      <polygon points="-11,-84 11,-84 7,-34 -7,-34" transform="rotate(240)"/>
      <polygon points="-11,-84 11,-84 7,-34 -7,-34" transform="rotate(300)"/>
    </g>
    <!-- Inter-spoke cutout notches (stencil armor slots) -->
    <g fill="{HEX_BG}">
      <rect x="-4" y="-96" width="8" height="22" transform="rotate(30)"/>
      <rect x="-4" y="-96" width="8" height="22" transform="rotate(90)"/>
      <rect x="-4" y="-96" width="8" height="22" transform="rotate(150)"/>
      <rect x="-4" y="-96" width="8" height="22" transform="rotate(210)"/>
      <rect x="-4" y="-96" width="8" height="22" transform="rotate(270)"/>
      <rect x="-4" y="-96" width="8" height="22" transform="rotate(330)"/>
    </g>
    <!-- Inner armor hub -->
    <polygon points="0,-38 33,-19 33,19 0,38 -33,19 -33,-19" fill="{HEX_BG}" stroke="{HEX_FG}" stroke-width="3.6"/>
    <circle cx="0" cy="0" r="18" fill="{HEX_FG}"/>
    <circle cx="0" cy="0" r="7.5" fill="{HEX_CRIMSON}"/>
    <circle cx="0" cy="0" r="2.6" fill="{HEX_BG}"/>
  </g>
  <!-- Micro stencil telemetry -->
  <text x="160" y="48" text-anchor="middle" font-family="monospace" font-size="9.5" font-weight="bold" letter-spacing="2.4" fill="{HEX_CARBON}">TK-421 // MK-IV</text>
  <text x="160" y="279" text-anchor="middle" font-family="monospace" font-size="9.5" font-weight="bold" letter-spacing="2.4" fill="{HEX_MUTED}">PLASTOID SPEC</text>
</svg>"""


def build_telemetry_bar_svg(sector_code: str, plate_num: int, width: int = 760, height: int = 86) -> str:
    """Clean tactical armor specification telemetry bar for offset & showcase plates."""
    serial = f"PL-{plate_num:02d} // 2880x1800"
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 760 86">
  <rect x="2" y="2" width="756" height="82" fill="{HEX_SURFACE}" fill-opacity="0.82" stroke="{HEX_BORDER}" stroke-width="1.6"/>
  <rect x="7" y="7" width="746" height="72" fill="none" stroke="{HEX_MUTED}" stroke-width="0.9" stroke-opacity="0.55"/>
  <!-- Corner tactical ticks -->
  <path d="M 2 18 L 2 2 L 18 2 M 742 2 L 758 2 L 758 18 M 2 68 L 2 84 L 18 84 M 742 84 L 758 84 L 758 68"
        fill="none" stroke="{HEX_CRIMSON}" stroke-width="2.4"/>
  <!-- Left stencil emblem ticks -->
  <g transform="translate(26 24)">
    <rect x="0" y="0" width="8" height="38" fill="{HEX_FG}"/>
    <rect x="13" y="0" width="4" height="38" fill="{HEX_CARBON}"/>
    <rect x="22" y="0" width="2" height="38" fill="{HEX_MUTED}"/>
    <rect x="29" y="10" width="6" height="18" fill="{HEX_CRIMSON}"/>
  </g>
  <!-- Center tactical rangefinder scale -->
  <line x1="88" y1="45" x2="478" y2="45" stroke="{HEX_MUTED}" stroke-width="1.1"/>
  <g stroke="{HEX_CARBON}" stroke-width="1.3">
    <line x1="110" y1="38" x2="110" y2="52"/>
    <line x1="156" y1="41" x2="156" y2="49"/>
    <line x1="202" y1="38" x2="202" y2="52"/>
    <line x1="248" y1="41" x2="248" y2="49"/>
    <line x1="294" y1="36" x2="294" y2="54"/>
    <line x1="340" y1="41" x2="340" y2="49"/>
    <line x1="386" y1="38" x2="386" y2="52"/>
    <line x1="432" y1="41" x2="432" y2="49"/>
  </g>
  <polygon points="386,29 392,36 380,36" fill="{HEX_CRIMSON}"/>
  <text x="88" y="24" font-family="monospace" font-size="11.5" font-weight="bold" letter-spacing="2.2" fill="{HEX_CARBON}">ARMOR COMPOSITE // #E9E8E4</text>
  <text x="88" y="72" font-family="monospace" font-size="11" letter-spacing="2.0" fill="{HEX_MUTED}">OPTIC VISOR // #141517 • CRIMSON // #B8292F</text>
  <!-- Vertical divider -->
  <line x1="504" y1="16" x2="504" y2="70" stroke="{HEX_MUTED}" stroke-width="1.0" stroke-dasharray="3 3"/>
  <!-- Right telemetry block -->
  <text x="524" y="37" font-family="monospace" font-size="14" font-weight="bold" letter-spacing="2.0" fill="{HEX_FG}">{sector_code}</text>
  <text x="524" y="61" font-family="monospace" font-size="12" letter-spacing="1.6" fill="{HEX_MUTED}">{serial}</text>
  <!-- Status pips -->
  <rect x="724" y="22" width="9" height="9" fill="{HEX_FG}"/>
  <rect x="724" y="38" width="9" height="9" fill="{HEX_MUTED}"/>
  <rect x="724" y="54" width="9" height="9" fill="{HEX_CRIMSON}"/>
</svg>"""


def build_corner_mark_svg(size: int = 72) -> str:
    """Small subtle tactical registration reticle stamped inside top-right of artwork aperture."""
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 72 72">
  <rect x="8" y="8" width="56" height="56" rx="2" fill="{HEX_FG}" fill-opacity="0.62"/>
  <path d="M 16 26 L 16 16 L 26 16 M 46 16 L 56 16 L 56 26 M 16 46 L 16 56 L 26 56 M 46 56 L 56 56 L 56 46"
        fill="none" stroke="{HEX_BG}" stroke-width="2.0" stroke-linecap="square"/>
  <circle cx="36" cy="36" r="10" fill="none" stroke="{HEX_BG}" stroke-width="1.6"/>
  <circle cx="36" cy="36" r="3.2" fill="{HEX_BRIGHT_CRIMSON}"/>
</svg>"""


def draw_double_hairline_frame(
    draw: ImageDraw.ImageDraw,
    box: tuple[int, int, int, int],
    bracket_len: int = 34,
    bracket_gap: int = 12,
    outer_color: tuple[int, int, int, int] = (*BORDER_CARBON, 235),
    inner_color: tuple[int, int, int, int] = (*GUNMETAL_GREY, 185),
    accent_color: tuple[int, int, int, int] = (*TACTICAL_CRIMSON, 230),
) -> None:
    """Draw crisp double hairline borders (#1c1d20 / #52565c) + tactical corner brackets."""
    x0, y0, x1, y1 = box
    # Outer hairline
    draw.rectangle([x0, y0, x1, y1], outline=outer_color, width=2)
    # Inner hairline (7px inset)
    draw.rectangle([x0 + 7, y0 + 7, x1 - 7, y1 - 7], outline=inner_color, width=1)

    # Tactical L-shaped corner brackets outside the frame
    bx0, by0, bx1, by1 = x0 - bracket_gap, y0 - bracket_gap, x1 + bracket_gap, y1 + bracket_gap
    b_col = (*VISOR_BLACK, 235)
    # Top-left
    draw.line([(bx0, by0 + bracket_len), (bx0, by0), (bx0 + bracket_len, by0)], fill=b_col, width=3)
    # Top-right
    draw.line([(bx1 - bracket_len, by0), (bx1, by0), (bx1, by0 + bracket_len)], fill=b_col, width=3)
    # Bottom-left
    draw.line([(bx0, by1 - bracket_len), (bx0, by1), (bx0 + bracket_len, by1)], fill=b_col, width=3)
    # Bottom-right
    draw.line([(bx1 - bracket_len, by1), (bx1, by1), (bx1, by1 - bracket_len)], fill=b_col, width=3)

    # Restrained Tactical Crimson corner registration pips
    pip = 5
    for px, py in [(bx0, by0), (bx1 - pip, by0), (bx0, by1 - pip), (bx1 - pip, by1 - pip)]:
        draw.rectangle([px, py, px + pip, py + pip], fill=accent_color)


# ---------------------------------------------------------------------------
# 3. Artwork Preparation (Strict Zero-Distortion Aspect Containment)
# ---------------------------------------------------------------------------

def prepare_artwork(src_path: Path, max_w: int, max_h: int) -> tuple[Image.Image, float, float]:
    """Load source image and scale strictly preserving native aspect ratio.
    Zero stretching, zero squishing, zero cropping.
    """
    with Image.open(src_path) as raw:
        rgb = raw.convert("RGB")
        src_w, src_h = rgb.size

    native_ar = src_w / src_h
    scale = min(max_w / src_w, max_h / src_h)
    new_w = max(1, int(round(src_w * scale)))
    new_h = max(1, int(round(src_h * scale)))
    resized = rgb.resize((new_w, new_h), Image.Resampling.LANCZOS)
    rendered_ar = new_w / new_h
    return resized, native_ar, rendered_ar


def paste_framed_artwork(
    canvas: Image.Image,
    art: Image.Image,
    cx: int,
    cy: int,
    corner_mark: Image.Image,
) -> tuple[int, int, int, int]:
    """Composite framed artwork with a subtle light-mode studio drop shadow,
    clean dark aperture mat, double hairline borders, and tactical corner brackets.
    """
    aw, ah = art.size
    ax = int(round(cx - aw / 2))
    ay = int(round(cy - ah / 2))

    # Crisp dark matte bevel (10px around art) + double hairline technical frame
    mat_pad = 10
    fx0, fy0 = ax - mat_pad - 12, ay - mat_pad - 12
    fx1, fy1 = ax + aw + mat_pad + 12, ay + ah + mat_pad + 12

    # Soft studio contact shadow underneath the framed plate
    shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sdraw = ImageDraw.Draw(shadow)
    sdraw.rectangle([fx0 + 6, fy0 + 10, fx1 + 10, fy1 + 14], fill=(20, 21, 23, 38))
    shadow = shadow.filter(ImageFilter.GaussianBlur(radius=14))
    canvas.alpha_composite(shadow)

    draw = ImageDraw.Draw(canvas)
    # Recessed weathered ash mat card behind frame
    draw.rectangle([fx0, fy0, fx1, fy1], fill=(*WEATHERED_ASH, 255))
    # Crisp visor-black aperture liner directly around artwork
    draw.rectangle([ax - 3, ay - 3, ax + aw + 2, ay + ah + 2], fill=(*VISOR_BLACK, 255))

    # Paste zero-distortion artwork
    canvas.paste(art.convert("RGBA"), (ax, ay))

    # Stamp subtle corner reticle in top-right of artwork
    cm_w, cm_h = corner_mark.size
    canvas.alpha_composite(corner_mark, (ax + aw - cm_w - 18, ay + 18))

    # Double hairline borders + tactical corner brackets
    draw_double_hairline_frame(draw, (fx0, fy0, fx1, fy1), bracket_len=36, bracket_gap=14)
    return (fx0, fy0, fx1, fy1)


# ---------------------------------------------------------------------------
# 4. Outer Technical Plate Border & Colophon
# ---------------------------------------------------------------------------

def draw_outer_plate_chrome(canvas: Image.Image, fonts: FontBank, plate: PlateSpec) -> None:
    """Draw outer technical drafting border (safely inside the 48px exact #e9e8e4 margin)."""
    draw = ImageDraw.Draw(canvas)
    m = 62  # >= 48px guarantees outer 48px perimeter stays 100% pure #e9e8e4!
    x0, y0, x1, y1 = m, m, WIDTH - m, HEIGHT - m

    # Outer & inner technical hairlines
    draw.rectangle([x0, y0, x1, y1], outline=(*BORDER_CARBON, 195), width=2)
    draw.rectangle([x0 + 8, y0 + 8, x1 - 8, y1 - 8], outline=(*GUNMETAL_GREY, 125), width=1)

    # Corner L-brackets on outer frame
    bl = 28
    for (cx, cy, dx, dy) in [(x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)]:
        draw.line([(cx, cy + dy * bl), (cx, cy), (cx + dx * bl, cy)], fill=(*VISOR_BLACK, 235), width=3)
        draw.rectangle([cx - 3, cy - 3, cx + 3, cy + 3], fill=(*TACTICAL_CRIMSON, 230))

    # Top-left micro specification tag & bottom-right TECHAERIS colophon
    f_micro = fonts.get("mono_med", 18)
    f_colophon = fonts.get("mono_med", 20)
    origin_tag = "ORIGINAL ARTWORK" if plate.is_original else "CURATED ARCHIVE"
    draw_tracked_text(
        draw,
        (x0 + 26, y0 + 18),
        f"IMPERIAL TROOPER // {origin_tag} // PLATE {plate.plate_num:02d}",
        f_micro,
        (*STEEL_GREY, 225),
        tracking=2.4,
        align="left",
    )
    draw_tracked_text(
        draw,
        (x1 - 26, y1 - 38),
        BUILT_BY_TEXT,
        f_colophon,
        (*GUNMETAL_GREY, 225),
        tracking=2.6,
        align="right",
    )


# ---------------------------------------------------------------------------
# 5. Plate Renderers (Offset Left/Right & Centered Showcase)
# ---------------------------------------------------------------------------

def render_plate(
    plate: PlateSpec,
    src_path: Path,
    fonts: FontBank,
    crest_lg: Image.Image,
    crest_sm: Image.Image,
    corner_mark: Image.Image,
) -> tuple[Image.Image, float, float]:
    canvas = make_plastoid_canvas(seed=42100 + plate.plate_num, layout=plate.layout)
    draw_outer_plate_chrome(canvas, fonts, plate)
    draw = ImageDraw.Draw(canvas)

    if plate.layout in ("offset_left", "offset_right"):
        # Strict 16:10 / 16:9 artwork container with generous negative space for technical typography
        max_w, max_h = 1520, 1140
        art, native_ar, rendered_ar = prepare_artwork(src_path, max_w, max_h)

        if plate.layout == "offset_left":
            art_cx = 930
            col_cx = 2235
        else:
            art_cx = WIDTH - 930
            col_cx = WIDTH - 2235

        art_cy = HEIGHT // 2 + 8
        paste_framed_artwork(canvas, art, art_cx, art_cy, corner_mark)

        # Typography & Crest Editorial Column
        cw, ch = crest_lg.size
        crest_y = 335
        canvas.alpha_composite(crest_lg, (int(col_cx - cw // 2), crest_y))

        # Bold stacked stencil title
        f_title = fonts.get("display_bold", 104)
        f_sub = fonts.get("sub_sans", 24)
        f_stage = fonts.get("mono_bold", 22)

        t1_y = crest_y + ch + 54
        draw_tracked_text(draw, (col_cx, t1_y), TITLE_LINE_1, f_title, (*VISOR_BLACK, 255), tracking=14.0, align="center")
        t2_y = t1_y + 114
        draw_tracked_text(draw, (col_cx, t2_y), TITLE_LINE_2, f_title, (*VISOR_BLACK, 255), tracking=14.0, align="center")

        # Subtitle + Tactical Crimson diamond divider
        sub_y = t2_y + 132
        draw_tracked_text(draw, (col_cx, sub_y), SUBTITLE_TEXT, f_sub, (*GUNMETAL_GREY, 255), tracking=4.5, align="center")

        div_y = sub_y + 52
        draw.line([(col_cx - 320, div_y), (col_cx - 22, div_y)], fill=(*BORDER_CARBON, 200), width=2)
        draw.line([(col_cx + 22, div_y), (col_cx + 320, div_y)], fill=(*BORDER_CARBON, 200), width=2)
        draw.polygon(
            [(col_cx, div_y - 8), (col_cx + 8, div_y), (col_cx, div_y + 8), (col_cx - 8, div_y)],
            fill=(*TACTICAL_CRIMSON, 255),
        )

        # Stage / Plate label
        stage_y = div_y + 30
        draw_tracked_text(
            draw,
            (col_cx, stage_y),
            f"PLATE {plate.plate_num:02d} // {plate.stage_label}",
            f_stage,
            (*MATTE_CARBON, 245),
            tracking=4.0,
            align="center",
        )

        # Tactical armor specification telemetry bar
        tbar = render_svg_image(build_telemetry_bar_svg(plate.sector_code, plate.plate_num, 720, 82), 720, 82)
        canvas.alpha_composite(tbar, (int(col_cx - tbar.width // 2), stage_y + 68))

    else:
        # Full-Width Centered Showcase Hero Layout
        max_w, max_h = 1920, 1140
        art, native_ar, rendered_ar = prepare_artwork(src_path, max_w, max_h)
        paste_framed_artwork(canvas, art, WIDTH // 2, 720, corner_mark)

        # Compact crest + single-line centered title below hero plate
        cw, ch = crest_sm.size
        crest_y = 1326
        canvas.alpha_composite(crest_sm, (WIDTH // 2 - cw // 2, crest_y))

        f_title = fonts.get("display_bold", 68)
        f_sub = fonts.get("sub_sans", 22)
        f_stage = fonts.get("mono_bold", 20)

        ty = crest_y + ch + 18
        draw_tracked_text(draw, (WIDTH // 2, ty), TITLE_SINGLE, f_title, (*VISOR_BLACK, 255), tracking=15.0, align="center")

        sub_y = ty + 84
        draw_tracked_text(draw, (WIDTH // 2, sub_y), SUBTITLE_TEXT, f_sub, (*GUNMETAL_GREY, 255), tracking=5.0, align="center")

        div_y = sub_y + 38
        draw.line([(WIDTH // 2 - 360, div_y), (WIDTH // 2 - 18, div_y)], fill=(*BORDER_CARBON, 185), width=2)
        draw.line([(WIDTH // 2 + 18, div_y), (WIDTH // 2 + 360, div_y)], fill=(*BORDER_CARBON, 185), width=2)
        draw.polygon(
            [(WIDTH // 2, div_y - 7), (WIDTH // 2 + 7, div_y), (WIDTH // 2, div_y + 7), (WIDTH // 2 - 7, div_y)],
            fill=(*TACTICAL_CRIMSON, 255),
        )

        draw_tracked_text(
            draw,
            (WIDTH // 2, div_y + 20),
            f"PLATE {plate.plate_num:02d} // {plate.stage_label} • SHOWCASE",
            f_stage,
            (*MATTE_CARBON, 240),
            tracking=4.0,
            align="center",
        )

        # Compact telemetry widget bottom-left inside outer chrome
        tbar = render_svg_image(build_telemetry_bar_svg(plate.sector_code, plate.plate_num, 540, 62), 540, 62)
        canvas.alpha_composite(tbar, (92, HEIGHT - 156))

    return canvas.convert("RGB"), native_ar, rendered_ar


# ---------------------------------------------------------------------------
# 6. README Hero Banner (1600x900 Light-Mode Weathered Plastoid)
# ---------------------------------------------------------------------------

def render_hero_banner(left_art_path: Path, right_art_path: Path, fonts: FontBank, out_path: Path) -> None:
    bw, bh = 1600, 900
    canvas = make_plastoid_canvas(seed=42199, layout="showcase", width=bw, height=bh)
    draw = ImageDraw.Draw(canvas)

    # Outer technical border
    m = 26
    draw.rectangle([m, m, bw - m, bh - m], outline=(*BORDER_CARBON, 200), width=2)
    draw.rectangle([m + 6, m + 6, bw - m - 6, bh - m - 6], outline=(*GUNMETAL_GREY, 130), width=1)
    for (cx, cy, dx, dy) in [(m, m, 1, 1), (bw - m, m, -1, 1), (m, bh - m, 1, -1), (bw - m, bh - m, -1, -1)]:
        draw.line([(cx, cy + dy * 20), (cx, cy), (cx + dx * 20, cy)], fill=(*VISOR_BLACK, 240), width=3)
        draw.rectangle([cx - 2, cy - 2, cx + 2, cy + 2], fill=(*TACTICAL_CRIMSON, 235))

    # Two flanking original TECHAERIS artworks (center-cropped cleanly into portrait hero panels for banner only)
    def fit_panel(p: Path, pw: int, ph: int) -> Image.Image:
        with Image.open(p) as raw:
            im = raw.convert("RGB")
            iw, ih = im.size
            scale = max(pw / iw, ph / ih)
            nw, nh = int(round(iw * scale)), int(round(ih * scale))
            im = im.resize((nw, nh), Image.Resampling.LANCZOS)
            lx = (nw - pw) // 2
            ly = (nh - ph) // 2
            return im.crop((lx, ly, lx + pw, ly + ph))

    pw, ph = 390, 620
    py = (bh - ph) // 2
    for px, pth in [(86, left_art_path), (bw - 86 - pw, right_art_path)]:
        panel = fit_panel(pth, pw, ph)
        draw.rectangle([px - 10, py - 10, px + pw + 10, py + ph + 10], fill=(*WEATHERED_ASH, 255))
        draw.rectangle([px - 2, py - 2, px + pw + 1, py + ph + 1], fill=(*VISOR_BLACK, 255))
        canvas.paste(panel.convert("RGBA"), (px, py))
        draw_double_hairline_frame(draw, (px - 12, py - 12, px + pw + 12, py + ph + 12), bracket_len=20, bracket_gap=8)

    # Center editorial column
    ccx = bw // 2
    crest = render_svg_image(build_imperial_crest_svg(230), 230, 230)
    canvas.alpha_composite(crest, (ccx - 115, 118))

    f_title = fonts.get("display_bold", 70)
    f_sub = fonts.get("sub_sans", 18)
    f_meta = fonts.get("mono_bold", 15)

    draw_tracked_text(draw, (ccx, 382), TITLE_LINE_1, f_title, (*VISOR_BLACK, 255), tracking=10.0, align="center")
    draw_tracked_text(draw, (ccx, 460), TITLE_LINE_2, f_title, (*VISOR_BLACK, 255), tracking=10.0, align="center")
    draw_tracked_text(draw, (ccx, 558), SUBTITLE_TEXT, f_sub, (*GUNMETAL_GREY, 255), tracking=3.5, align="center")

    draw.line([(ccx - 230, 602), (ccx - 16, 602)], fill=(*BORDER_CARBON, 200), width=2)
    draw.line([(ccx + 16, 602), (ccx + 230, 602)], fill=(*BORDER_CARBON, 200), width=2)
    draw.polygon([(ccx, 595), (ccx + 7, 602), (ccx, 609), (ccx - 7, 602)], fill=(*TACTICAL_CRIMSON, 255))

    draw_tracked_text(
        draw,
        (ccx, 628),
        "OMARCHY 4.6+ LIGHT THEME // PLASTOID WHITE & CRIMSON",
        f_meta,
        (*MATTE_CARBON, 240),
        tracking=2.0,
        align="center",
    )

    tbar = render_svg_image(build_telemetry_bar_svg("TK-421 // LIGHT", 23, 470, 56), 470, 56)
    canvas.alpha_composite(tbar, (ccx - 235, 686))

    draw_tracked_text(
        draw,
        (bw - m - 18, bh - m - 28),
        BUILT_BY_TEXT,
        fonts.get("mono_med", 15),
        (*GUNMETAL_GREY, 225),
        tracking=2.0,
        align="right",
    )

    canvas.convert("RGB").save(out_path, format="JPEG", quality=92, optimize=True)


def resolve_source(filename: str, source_dir: Path, cleaned_dir: Path | None) -> Path:
    if cleaned_dir is not None:
        stem = Path(filename).stem
        cand = cleaned_dir / f"clean_{stem}.png"
        if cand.is_file():
            return cand
    cand = source_dir / filename
    if cand.is_file():
        return cand
    raise FileNotFoundError(f"Source wallpaper not found: {filename}")


def save_clean_webp(img: Image.Image, out_path: Path, quality: int = WEBP_QUALITY) -> None:
    """Save crisp WebP with stripped EXIF/ICC metadata."""
    img.save(out_path, format="WEBP", quality=quality, method=6)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate Imperial Trooper Weathered Plastoid wallpapers.")
    parser.add_argument("--source-dir", type=Path, required=True, help="Directory of source wallpapers")
    parser.add_argument("--cleaned-dir", type=Path, default=None, help="Optional directory of watermark-cleaned originals (clean_wp_*.png)")
    parser.add_argument("--output-dir", type=Path, required=True, help="Output directory for 2880x1800 WebP wallpapers")
    parser.add_argument("--assets-dir", type=Path, default=None, help="Optional assets directory for README previews & hero banner")
    parser.add_argument("--workers", type=int, default=4, help="Parallel worker count")
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    if args.assets_dir:
        args.assets_dir.mkdir(parents=True, exist_ok=True)

    fonts = FontBank()
    crest_lg = render_svg_image(build_imperial_crest_svg(330), 330, 330)
    crest_sm = render_svg_image(build_imperial_crest_svg(152), 152, 152)
    corner_mark = render_svg_image(build_corner_mark_svg(64), 64, 64)

    preview_map = {
        1: "preview-offset-01.webp",
        2: "preview-offset-02.webp",
        6: "preview-offset-06.webp",
        19: "preview-showcase-19.webp",
    }

    def process_one(plate: PlateSpec) -> str:
        src_path = resolve_source(plate.filename, args.source_dir, args.cleaned_dir)
        out_name = f"it_{plate.plate_num:02d}_{plate.slug}.webp"
        out_path = args.output_dir / out_name
        img, native_ar, rendered_ar = render_plate(plate, src_path, fonts, crest_lg, crest_sm, corner_mark)
        save_clean_webp(img, out_path, WEBP_QUALITY)

        if args.assets_dir and plate.plate_num in preview_map:
            thumb = img.resize((1200, 750), Image.Resampling.LANCZOS)
            save_clean_webp(thumb, args.assets_dir / preview_map[plate.plate_num], 80)

        ar_delta = abs(native_ar - rendered_ar)
        return f"  [{plate.plate_num:02d}/23] {out_name:44s} ({out_path.stat().st_size // 1024:3d} KB, AR delta={ar_delta:.5f})"

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        for line in pool.map(process_one, PLATES):
            print(line, flush=True)

    if args.assets_dir:
        left_p = resolve_source("wp_3.jpg", args.source_dir, args.cleaned_dir)
        right_p = resolve_source("wp_5.jpg", args.source_dir, args.cleaned_dir)
        banner_out = args.assets_dir / "imperial-trooper-banner.jpg"
        render_hero_banner(left_p, right_p, fonts, banner_out)
        print(f"  [BANNER] {banner_out.name} ({banner_out.stat().st_size // 1024} KB)")

    print(f"Done: rendered {len(PLATES)} native 2880x1800 WebP wallpapers into {args.output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
