<div align="center">

<img src="assets/imperial-trooper-banner.jpg" alt="Imperial Trooper — Weathered Plastoid Light-Mode Theme for Omarchy 4.6+ Banner" width="100%" />

# Imperial Trooper — Weathered Plastoid for Omarchy

**A clean, tactical, light-mode Plastoid Off-White, Visor Black & Tactical Crimson theme for Omarchy 4.6+, Arch Linux & Hyprland**

[![Omarchy 4.6+](https://img.shields.io/badge/Omarchy-4.6%2B-b8292f?style=for-the-badge&labelColor=e9e8e4)](https://omarchy.org/)
[![Mode: Light](https://img.shields.io/badge/Mode-Light-141517?style=for-the-badge&labelColor=e9e8e4)](#color-palette--weathered-plastoid)
[![Hyprland](https://img.shields.io/badge/Hyprland-Wayland-3f4247?style=for-the-badge&labelColor=e9e8e4)](https://hyprland.org/)
[![Strata](https://img.shields.io/badge/Strata%20%26%20Flea-Quattro%20Sync-2e5077?style=for-the-badge&labelColor=e9e8e4)](#what-is-themed)
[![License: MIT](https://img.shields.io/badge/License-MIT-3a6b4c?style=for-the-badge&labelColor=e9e8e4)](LICENSE)

<br />

### Quick One-Line Install (Omarchy 4.6+)

```bash
omarchy-theme-install https://github.com/techaeris/omarchy-theme-imperial-trooper
```

</div>

---

## Overview

**Imperial Trooper — Weathered Plastoid** (`imperial-trooper`) is a true **light-mode** desktop theme for **Omarchy 4.6+**—pairing scuffed, dirty-white plastoid armor surfaces with sharp visor-black typography and restrained tactical crimson registration accents. Every color in [`colors.toml`](colors.toml) is contrast-validated via `omarchy agent look theme` for crisp, glare-free readability on light surfaces—anchoring the desktop in **Plastoid Off-White** (`#e9e8e4`), **Weathered Ash** (`#dcdad4`), **Armor Seam Grey** (`#c8c6c0`), **Scuffed Durasteel** (`#cfcdc6`), **Visor Black** (`#141517`), **Deep Obsidian** (`#0a0a0b`), **Gunmetal Grey** (`#45494f`), and **Tactical Crimson** (`#b8292f` / `#991d23`), complemented by high-contrast tactical semantic colors (**Field Olive** `#315c41`, **Tactical Ochre** `#7a5811`, **Imperial Slate Blue** `#26466b`, **Muted Plum** `#63324b`, and **Sensor Teal** `#235a63`).

Built natively on Omarchy 4.6's `colors.toml` template engine—shipping **zero `.lua` or terminal config overrides**—so both `omarchy-theme-install` and `./install.sh` apply cleanly without dropped files.

> **Tip for `agy` / Hardcoded Dark-Mode CLI Tools:** Imperial Trooper is a light-mode theme (`#e9e8e4` background). If you use Antigravity CLI (`agy`) or another CLI tool that pins a hardcoded dark color scheme (such as `tokyo night`), text may appear washed out. Switch its color scheme to `terminal` (e.g., `"colorScheme": "terminal"` in `~/.gemini/antigravity-cli/settings.json`, or via `/config` / `/theme`) so it inherits your terminal's native light-mode ANSI palette cleanly.

### What Is Themed

- **Omarchy 4.6 Native Palette ([`colors.toml`](colors.toml)):** Drives Hyprland `45deg` active border gradients (`Tactical Crimson → Matte Carbon → Visor Black`), inactive borders (`Armor Seam Grey`), **Ghostty**, **Alacritty**, **Foot**, **Kitty**, **Neovim**, **Helix**, **VS Code**, **Qt**, **Obsidian**, **fcitx5**, and RGB keyboard backlighting directly via Omarchy's template engine.
- **Omarchy 4.6 Shell & Waybar ([`shell.toml`](shell.toml), [`waybar.css`](waybar.css)):** Skins the top bar, app launcher, Omarchy menu, notifications, OSD, polkit dialogs, background picker, and lockscreen with Plastoid Off-White & Weathered Ash surfaces, Scuffed Durasteel selections, and Tactical Crimson focus rings.
- **System Monitors, Browsers & Icons ([`btop.theme`](btop.theme), [`chromium.theme`](chromium.theme), [`icons.theme`](icons.theme)):** Dedicated light-mode Weathered Plastoid graphs for `btop`, matching Chromium/Helium browser chrome (`233,232,228`), and `Yaru-red` icon tinting.
- **GTK 3 & GTK 4 ([`gtk.css`](gtk.css) + [`hooks/60-gtk-css-sync`](hooks/60-gtk-css-sync)):** Cohesive Plastoid Off-White views, Weathered Ash sidebars & headers, Scuffed Durasteel selections, and Tactical Crimson accents across GTK 3 & GTK 4 apps.
- **File Managers (Strata & Flea):** Live **Omarchy Quattro** theme sync out of the box for both **Strata** and **Flea**, plus a standalone [`strata.toml`](strata.toml) custom palette for Strata's theme library.
- **23 Native `2880x1800` WebP Wallpapers (0% Distortion, Stripped Metadata):** 17 alternating Weathered Plastoid Technical Plates (`it_01`–`it_17`) + 6 full-width centered Showcase hero variants (`it_18`–`it_23`), anchored by **5 original TECHAERIS artworks** alongside 12 curated trooper wallpapers, plus [`scripts/adapt-wallpapers.sh`](scripts/adapt-wallpapers.sh) for seamless `#e9e8e4` edge extension on 16:9, 21:9, 32:9, and portrait external monitors.
- **Custom Cursor Pack ([`cursors/TK-421-Reticle/`](cursors/TK-421-Reticle/)):** Dual multi-size XCursor (`24`, `32`, `48` px, 94 symlinks/aliases) + native SVG Hyprcursor (`24` `.hlc` archives) featuring a crisp **matte-black & tactical-crimson crosshair / stencil arrow pointer** engineered for light `#e9e8e4` backgrounds and an **8-frame rotating tactical rangefinder / stencil wait spinner**.
- **Fastfetch Layout ([`fastfetch/`](fastfetch/)):** Minimal geometric Imperial-style tactical stencil crest ASCII art ([`fastfetch/imperial-trooper.txt`](fastfetch/imperial-trooper.txt)) and light-mode contrast-tuned [`fastfetch/config.jsonc`](fastfetch/config.jsonc).
- **2 Lockscreen Explorer QML Presets ([`lock-designs/ImperialPlastoid.qml`](lock-designs/ImperialPlastoid.qml) & [`lock-designs/ImperialHUD.qml`](lock-designs/ImperialHUD.qml)):** Centered visor-black stencil clock with tactical corner brackets on weathered off-white (`ImperialPlastoid.qml`) and asymmetric side-aligned TK-421 armor specification HUD with a crimson pip accent (`ImperialHUD.qml`).

---

## Desktop Showcase

<div align="center">
  <img src="preview.png" alt="Imperial Trooper — Weathered Plastoid Light-Mode Desktop Showcase" width="100%" />
  <br />
  <em>Omarchy 4.6 light-mode desktop featuring Plate 01 (Corridor Garrison — Original TECHAERIS Artwork), themed shell bar, terminal, and Weathered Plastoid UI chrome</em>
</div>

---

## Wallpaper Collection (`2880x1800` WebP • Zero Distortion)

All **23 master wallpapers** in [`backgrounds/`](backgrounds/) are rendered at native `2880x1800` (16:10) as crisp WebP (`-quality 82`, stripped metadata) with strict aspect-ratio containment (zero cropping or stretching), a **Plastoid Off-White** (`#e9e8e4`) technical drafting canvas with faint architectural grid lines, double hairline `#1c1d20` / `#52565c` framing with tactical corner brackets, and exact `#e9e8e4` outer 48px margins for seamless multi-monitor edge extension.

> **Artwork Origin:** **5 wallpapers are original TECHAERIS artwork** (`it_01`–`it_05` Offset Technical Plates and their full-width `it_18`–`it_22` Showcase hero variants, cleanly stripped of corner watermarks), while the remaining 12 wallpapers (`it_06`–`it_17` and `it_23`) are curated from across the web.

| Plate 01 — Corridor Garrison (Left • Original Art) | Plate 02 — Mk-IV Plastoid Helm (Right • Original Art) |
| :---: | :---: |
| [![Plate 01 Corridor Garrison](assets/preview-offset-01.webp)](backgrounds/it_01_plastoid_corridor_left.webp) | [![Plate 02 Mk-IV Plastoid Helm](assets/preview-offset-02.webp)](backgrounds/it_02_weathered_helmet_right.webp) |

| Plate 06 — Imperial Legion Mosaic (Right • Curated) | Plate 19 — Mk-IV Plastoid Helm Showcase (Centered • Original Art) |
| :---: | :---: |
| [![Plate 06 Imperial Legion Mosaic](assets/preview-offset-06.webp)](backgrounds/it_06_legion_mosaic_right.webp) | [![Plate 19 Mk-IV Plastoid Helm Showcase](assets/preview-showcase-19.webp)](backgrounds/it_19_showcase_weathered_helmet.webp) |

<details>
<summary><strong>View All 23 Wallpaper Plates (17 Offset Technical Plates + 6 Centered Showcase Hero Shots)</strong></summary>

#### Offset Weathered Plastoid Technical Plates (`it_01`–`it_17`, Alternating Left / Right)

1. [`it_01_plastoid_corridor_left.webp`](backgrounds/it_01_plastoid_corridor_left.webp) — Corridor Garrison (Offset Left) — **Original TECHAERIS Artwork**
2. [`it_02_weathered_helmet_right.webp`](backgrounds/it_02_weathered_helmet_right.webp) — Mk-IV Plastoid Helm (Offset Right) — **Original TECHAERIS Artwork**
3. [`it_03_hangar_bay_sentinel_left.webp`](backgrounds/it_03_hangar_bay_sentinel_left.webp) — Hangar Bay Sentinel (Offset Left) — **Original TECHAERIS Artwork**
4. [`it_04_tactical_profile_right.webp`](backgrounds/it_04_tactical_profile_right.webp) — Armor Profile Spec (Offset Right) — **Original TECHAERIS Artwork**
5. [`it_05_citadel_deck_watch_left.webp`](backgrounds/it_05_citadel_deck_watch_left.webp) — Citadel Deck Watch (Offset Left) — **Original TECHAERIS Artwork**
6. [`it_06_legion_mosaic_right.webp`](backgrounds/it_06_legion_mosaic_right.webp) — Imperial Legion Mosaic (Offset Right) — Curated Web Artwork
7. [`it_07_battle_worn_501st_left.webp`](backgrounds/it_07_battle_worn_501st_left.webp) — Battle-Scarred Garrison (Offset Left) — Curated Web Artwork
8. [`it_08_nebula_visor_drift_right.webp`](backgrounds/it_08_nebula_visor_drift_right.webp) — Vapor Drift Visor (Offset Right) — Curated Web Artwork
9. [`it_09_crimson_breach_left.webp`](backgrounds/it_09_crimson_breach_left.webp) — Crimson Breach Helm (Offset Left) — Curated Web Artwork
10. [`it_10_dune_assault_right.webp`](backgrounds/it_10_dune_assault_right.webp) — Outpost Desert Assault (Offset Right) — Curated Web Artwork
11. [`it_11_gloss_platoon_left.webp`](backgrounds/it_11_gloss_platoon_left.webp) — Inspection Formation (Offset Left) — Curated Web Artwork
12. [`it_12_orbital_recon_right.webp`](backgrounds/it_12_orbital_recon_right.webp) — Orbital Recon Patrol (Offset Right) — Curated Web Artwork
13. [`it_13_ridge_scout_left.webp`](backgrounds/it_13_ridge_scout_left.webp) — Forest Ridge Scout (Offset Left) — Curated Web Artwork
14. [`it_14_sandstorm_vanguard_right.webp`](backgrounds/it_14_sandstorm_vanguard_right.webp) — Sandstorm Vanguard (Offset Right) — Curated Web Artwork
15. [`it_15_ember_shatter_left.webp`](backgrounds/it_15_ember_shatter_left.webp) — Thermal Breach Shatter (Offset Left) — Curated Web Artwork
16. [`it_16_shadow_commando_right.webp`](backgrounds/it_16_shadow_commando_right.webp) — Shadow Spec Commando (Offset Right) — Curated Web Artwork
17. [`it_17_stencil_monochrome_left.webp`](backgrounds/it_17_stencil_monochrome_left.webp) — Monochrome Stencil (Offset Left) — Curated Web Artwork

#### Centered Showcase Variants (`it_18`–`it_23`, Landscape Hero Shots)

18. [`it_18_showcase_plastoid_corridor.webp`](backgrounds/it_18_showcase_plastoid_corridor.webp) — Showcase: Corridor Garrison — **Original TECHAERIS Artwork**
19. [`it_19_showcase_weathered_helmet.webp`](backgrounds/it_19_showcase_weathered_helmet.webp) — Showcase: Mk-IV Plastoid Helm — **Original TECHAERIS Artwork**
20. [`it_20_showcase_hangar_bay_sentinel.webp`](backgrounds/it_20_showcase_hangar_bay_sentinel.webp) — Showcase: Hangar Bay Sentinel — **Original TECHAERIS Artwork**
21. [`it_21_showcase_tactical_profile.webp`](backgrounds/it_21_showcase_tactical_profile.webp) — Showcase: Armor Profile Spec — **Original TECHAERIS Artwork**
22. [`it_22_showcase_citadel_deck_watch.webp`](backgrounds/it_22_showcase_citadel_deck_watch.webp) — Showcase: Citadel Deck Watch — **Original TECHAERIS Artwork**
23. [`it_23_showcase_legion_mosaic.webp`](backgrounds/it_23_showcase_legion_mosaic.webp) — Showcase: Imperial Legion Mosaic — Curated Web Artwork

</details>

---

## Color Palette — "Weathered Plastoid"

All foreground and semantic accent colors are contrast-validated on **Plastoid Off-White** (`#e9e8e4`) via `omarchy agent look theme`.

| Role | Name | Hex | Contrast on `#e9e8e4` |
| :--- | :--- | :---: | :---: |
| Background (`color0`) | Plastoid Off-White | `#e9e8e4` | — |
| Dark / Secondary Surface | Weathered Ash | `#dcdad4` | — |
| Raised Surface (`color8`) | Armor Seam Grey | `#c8c6c0` | — |
| Selection Background | Scuffed Durasteel | `#cfcdc6` | — |
| Foreground (`color7`) | Visor Black | `#141517` | `14.90:1` (AAA) |
| Bright Foreground (`color15`) | Deep Obsidian | `#0a0a0b` | `16.14:1` (AAA) |
| Light Foreground / Neutral Dark | Matte Carbon | `#32353a` | `10.04:1` (AAA) |
| Muted | Gunmetal Grey | `#45494f` | `7.39:1` (AAA) |
| Dark Foreground / Neutral | Steel Grey | `#4d5157` | `6.51:1` (AA+) |
| Neutral Border Accent | Brushed Alloy | `#8a8d94` | — |
| Primary Accent (`color1` / `color9`) | Tactical Crimson | `#b8292f` / `#991d23` | `5.04:1` / `6.70:1` (AA) |
| Green (`color2` / `color10`) | Field Olive | `#315c41` / `#244731` | `6.26:1` / `8.48:1` (AA/AAA) |
| Yellow / Amber (`color3` / `color11`) | Tactical Ochre | `#7a5811` / `#61440b` | `5.30:1` / `7.32:1` (AA/AAA) |
| Blue (`color4` / `color12`) | Imperial Slate Blue | `#26466b` / `#1b3452` | `7.89:1` / `10.32:1` (AAA) |
| Magenta (`color5` / `color13`) | Muted Plum | `#63324b` / `#4d2339` | `8.20:1` / `10.61:1` (AAA) |
| Cyan (`color6` / `color14`) | Sensor Teal | `#235a63` / `#18454d` | `6.31:1` / `8.58:1` (AA/AAA) |

---

## Installation

### Option 1: Omarchy CLI (Recommended)

```bash
omarchy-theme-install https://github.com/techaeris/omarchy-theme-imperial-trooper
```

### Option 2: Manual / Full Local Install (Includes Multi-Monitor Adapter, GTK Hook & Strata Palette)

```bash
git clone https://github.com/techaeris/omarchy-theme-imperial-trooper.git
cd omarchy-theme-imperial-trooper
./install.sh
omarchy-theme-set imperial-trooper
```

### Using Tern?

This theme works automatically with **[Omarchy for Tern](https://github.com/acrogenesis/tern-omarchy)** by [@acrogenesis](https://github.com/acrogenesis). Install the plugin once inside Tern and it will sync your tabs, sidebar, cursor, selection, and all 16 ANSI colors live whenever you switch Omarchy themes:

```bash
tern plugin install github.com/acrogenesis/tern-omarchy
```

### Bundled Companion Extras

#### 1. `TK-421-Reticle` Custom Cursor Pack (XCursor + Hyprcursor)

<div align="center">
  <img src="assets/cursor-preview.png" alt="TK-421-Reticle Custom Cursor Pack Preview — Matte-Black & Tactical-Crimson Stencil Pointer, Crosshair & 8-Frame Rotating Rangefinder Wait Spinner" width="100%" />
  <br />
  <em>Dual multi-size XCursor (24/32/48px) &amp; native SVG Hyprcursor (<code>.hlc</code>) pack engineered for light Plastoid Off-White (<code>#e9e8e4</code>) surfaces</em>
</div>

<br />

```bash
mkdir -p ~/.local/share/icons
cp -a cursors/TK-421-Reticle ~/.local/share/icons/
hyprctl setcursor TK-421-Reticle 24
```

#### 2. Custom Imperial Trooper Fastfetch Layout (Light-Mode Tuned)

```bash
mkdir -p ~/.config/fastfetch
cp fastfetch/imperial-trooper.txt fastfetch/config.jsonc ~/.config/fastfetch/
```

#### 3. Lockscreen Explorer QML Designs (`ImperialPlastoid.qml` & `ImperialHUD.qml`)

| Centered Plastoid Stencil (`ImperialPlastoid.qml`) | Asymmetric Armor Spec HUD (`ImperialHUD.qml`) |
| :---: | :---: |
| ![ImperialPlastoid Lockscreen](assets/lockscreen-imperial-plastoid.webp) | ![ImperialHUD Lockscreen](assets/lockscreen-imperial-hud.webp) |

<div align="center">
  <em>Two optional Lockscreen Explorer presets: Centered Visor-Black Stencil Clock over Plate 18 (Corridor Garrison) &amp; Asymmetric Bottom-Left TK-421 Armor Spec HUD over Plate 02 (Mk-IV Plastoid Helm)</em>
</div>

<br />

```bash
mkdir -p ~/.config/omarchy/lock-designs
cp lock-designs/ImperialPlastoid.qml lock-designs/ImperialHUD.qml ~/.config/omarchy/lock-designs/
omarchy-shell lock rescanDesigns
```

#### 4. Custom ASCII Screensaver

<div align="center">
  <img src="assets/screensaver-preview.webp" alt="Imperial Trooper — Weathered Plastoid Custom ASCII Screensaver Preview" width="100%" />
  <br />
  <em>Custom Omarchy 4.6+ UTF-8 block-art screensaver (<code>screensaver/screensaver.txt</code>) featuring a high-contrast geometric Stormtrooper tactical helmet/visor stencil and <code>TK-421 // IMPERIAL TROOPER</code> callout, tuned for crisp readability on both light-mode Plastoid Off-White (<code>#e9e8e4</code>) and dark screensaver animations</em>
</div>

<br />

```bash
mkdir -p ~/.config/omarchy/branding
cp screensaver/screensaver.txt ~/.config/omarchy/branding/screensaver.txt
omarchy launch screensaver force
```

#### 5. Discord / Vencord Theme

A self-contained [`vencord.theme.css`](vencord.theme.css) theme file (compatible with **Vencord**, **Vesktop**, and **BetterDiscord**, with zero external `@import` dependencies) is included at the repository root to match **Imperial Trooper**'s light-mode weathered plastoid surfaces and imperial crimson accents.

1. Drop [`vencord.theme.css`](vencord.theme.css) into your Discord client's `themes/` folder (for example `~/.config/vesktop/themes/`, `~/.config/Vencord/themes/`, or `~/.config/BetterDiscord/themes/`):
   ```bash
   # Example for Vesktop (adjust path for Vencord or BetterDiscord)
   mkdir -p ~/.config/vesktop/themes
   cp vencord.theme.css ~/.config/vesktop/themes/imperial-trooper.theme.css
   ```
2. Open Discord/Vesktop → **Settings → Themes** (or **Vencord → Themes**) and enable **Imperial Trooper — Weathered Plastoid**.

---

## License & Attribution

All theme configuration files, color palette definitions (`colors.toml`, `shell.toml`, `btop.theme`, `strata.toml`, `waybar.css`, `gtk.css`, `chromium.theme`, `icons.theme`), installation hooks (`hooks/`), wallpaper generator and multi-monitor adaptation scripts (`scripts/`), custom `TK-421-Reticle` cursor builder and pack (`cursors/`), Lockscreen Explorer QML presets (`lock-designs/`), `fastfetch` ASCII emblem and configuration (`fastfetch/`), original branding artwork & technical plate overlays, and the **5 original TECHAERIS artworks** (`it_01`–`it_05` and `it_18`–`it_22`) are released under the **[MIT License](LICENSE)**.

> **Curated Wallpaper Note:** Five wallpapers in this collection are original TECHAERIS artwork (covered by the MIT License); the remaining 12 wallpapers (`it_06`–`it_17` and `it_23`) are curated from across the web and remain the property of their respective creators and rights holders.

---

<div align="center">
  <em>built by TECHAERIS</em>
</div>
