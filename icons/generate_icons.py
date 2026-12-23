#!/usr/bin/env python3
"""Regenerate Soarcast icon PNGs from the SVG masters in this folder.

Requires: pip install cairosvg pillow
"""
from __future__ import annotations

import io
from pathlib import Path

import cairosvg
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

WING = "M4.20 25.00Q14.10 -0.20 43.80 9.70Q21.30 7.90 4.20 25.00"
RIDGE = "m7 31 14-14 6 6 5-5 12 13-13-7-4 4-6-5Z"
WING_BOLD = "M3.40 25.40Q13.40 -2.20 44.60 8.80Q20.40 10.20 3.40 25.40"
RIDGE_BOLD = "m5.8 31.6 15.0-15.2 6.5 6.5 5.4-5.4 13.0 14.1-14.0-7.6-4.3 4.3-6.5-5.4Z"
# Lift the teal wing in mark units so it sits a little higher over the peaks.
WING_LIFT = 2.00


def render_svg(svg: str, size: int) -> Image.Image:
    png = cairosvg.svg2png(bytestring=svg.encode("utf-8"), output_width=size, output_height=size)
    return Image.open(io.BytesIO(png)).convert("RGB")


def save_rgb(im: Image.Image, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    im.convert("RGB").save(path, format="PNG", optimize=True)


def favicon_svg() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">
  <rect width="1024" height="1024" fill="#071018"/>
  <g transform="translate(32.00 164.00) scale(20.0000)">
    <path d="{WING_BOLD}" fill="#73f6de" transform="translate(0 -{WING_LIFT:.2f})"/>
    <path d="{RIDGE_BOLD}" fill="#c5e6ff"/>
  </g>
</svg>
'''


def background_svg() -> str:
    return '''<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">
  <defs>
    <linearGradient id="night" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#122033"/>
      <stop offset="0.48" stop-color="#0c1624"/>
      <stop offset="1" stop-color="#070c14"/>
    </linearGradient>
    <radialGradient id="dusk" cx="72%" cy="20%" r="42%">
      <stop offset="0" stop-color="#4d86ad" stop-opacity="0.28"/>
      <stop offset="0.38" stop-color="#2f6a86" stop-opacity="0.14"/>
      <stop offset="0.62" stop-color="#58e2cb" stop-opacity="0.07"/>
      <stop offset="1" stop-color="#58e2cb" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="horizon" cx="50%" cy="42%" r="50%">
      <stop offset="0" stop-color="#8abffb" stop-opacity="0.08"/>
      <stop offset="1" stop-color="#8abffb" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect width="1024" height="1024" fill="url(#night)"/>
  <rect width="1024" height="1024" fill="url(#dusk)"/>
  <rect width="1024" height="1024" fill="url(#horizon)"/>
</svg>
'''


def splash_svg() -> str:
    scale = 15.8
    tx = 1366 - 24 * scale
    ty = 1366 - 18 * scale
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="2732" height="2732" viewBox="0 0 2732 2732">
  <defs>
    <linearGradient id="night" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#122033"/>
      <stop offset="0.48" stop-color="#0c1624"/>
      <stop offset="1" stop-color="#070c14"/>
    </linearGradient>
    <radialGradient id="dusk" cx="72%" cy="20%" r="42%">
      <stop offset="0" stop-color="#4d86ad" stop-opacity="0.28"/>
      <stop offset="0.38" stop-color="#2f6a86" stop-opacity="0.14"/>
      <stop offset="0.62" stop-color="#58e2cb" stop-opacity="0.07"/>
      <stop offset="1" stop-color="#58e2cb" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="horizon" cx="50%" cy="42%" r="50%">
      <stop offset="0" stop-color="#8abffb" stop-opacity="0.08"/>
      <stop offset="1" stop-color="#8abffb" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect width="2732" height="2732" fill="url(#night)"/>
  <rect width="2732" height="2732" fill="url(#dusk)"/>
  <rect width="2732" height="2732" fill="url(#horizon)"/>
  <g transform="translate({tx:.2f} {ty:.2f}) scale({scale:.4f})">
    <path d="{WING}" fill="#58e2cb" transform="translate(0 -{WING_LIFT:.2f})"/>
    <path d="{RIDGE}" fill="#8abffb"/>
  </g>
</svg>
'''


def main() -> None:
    app = (HERE / "app-icon.svg").read_text(encoding="utf-8")
    maskable = (HERE / "app-icon-maskable.svg").read_text(encoding="utf-8")
    fav = favicon_svg()
    (HERE / "favicon.svg").write_text(fav, encoding="utf-8")

    save_rgb(render_svg(fav, 16), HERE / "favicon-16.png")
    save_rgb(render_svg(fav, 32), HERE / "favicon-32.png")
    save_rgb(render_svg(app, 180), HERE / "apple-touch-icon.png")
    save_rgb(render_svg(app, 192), HERE / "icon-192.png")
    save_rgb(render_svg(app, 512), HERE / "icon-512.png")
    save_rgb(render_svg(maskable, 512), HERE / "icon-512-maskable.png")

    icon_1024 = render_svg(app, 1024)
    save_rgb(icon_1024, ROOT / "ios-wrapper" / "assets" / "icon.png")
    save_rgb(icon_1024, ROOT / "ios-wrapper" / "assets" / "icon-only.png")
    save_rgb(render_svg(maskable, 1024), ROOT / "ios-wrapper" / "assets" / "icon-foreground.png")
    save_rgb(render_svg(background_svg(), 1024), ROOT / "ios-wrapper" / "assets" / "icon-background.png")
    save_rgb(
        icon_1024,
        ROOT / "ios-wrapper" / "ios" / "App" / "App" / "Assets.xcassets" / "AppIcon.appiconset" / "AppIcon-512@2x.png",
    )

    splash = render_svg(splash_svg(), 2732)
    splash_paths = [
        ROOT / "ios-wrapper" / "assets" / "splash.png",
        ROOT / "ios-wrapper" / "assets" / "splash-dark.png",
        ROOT / "ios-wrapper" / "ios" / "App" / "App" / "Assets.xcassets" / "Splash.imageset" / "Default@1x~universal~anyany.png",
        ROOT / "ios-wrapper" / "ios" / "App" / "App" / "Assets.xcassets" / "Splash.imageset" / "Default@2x~universal~anyany.png",
        ROOT / "ios-wrapper" / "ios" / "App" / "App" / "Assets.xcassets" / "Splash.imageset" / "Default@3x~universal~anyany.png",
        ROOT / "ios-wrapper" / "ios" / "App" / "App" / "Assets.xcassets" / "Splash.imageset" / "Default@1x~universal~anyany-dark.png",
        ROOT / "ios-wrapper" / "ios" / "App" / "App" / "Assets.xcassets" / "Splash.imageset" / "Default@2x~universal~anyany-dark.png",
        ROOT / "ios-wrapper" / "ios" / "App" / "App" / "Assets.xcassets" / "Splash.imageset" / "Default@3x~universal~anyany-dark.png",
    ]
    for path in splash_paths:
        save_rgb(splash, path)
    print("Regenerated Soarcast icons from SVG masters.")


if __name__ == "__main__":
    main()
