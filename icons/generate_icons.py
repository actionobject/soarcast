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

WING_BOLD = "M1.2 25.6Q12.0 -5.0 46.8 7.4Q19.6 9.4 1.2 25.6"
RIDGE_BOLD = "m5.8 31.6 15.0-15.2 6.5 6.5 5.4-5.4 13.0 14.1-14.0-7.6-4.3 4.3-6.5-5.4Z"


def render_svg(svg: str, size: int) -> Image.Image:
    png = cairosvg.svg2png(bytestring=svg.encode("utf-8"), output_width=size, output_height=size)
    return Image.open(io.BytesIO(png)).convert("RGB")


def save_rgb(im: Image.Image, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    im.convert("RGB").save(path, format="PNG", optimize=True)


def favicon_svg() -> str:
    scale = 20.0
    tx = 512 - 24 * scale
    ty = 524 - 18 * scale
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">
  <rect width="1024" height="1024" fill="#071018"/>
  <g transform="translate({tx:.2f} {ty:.2f}) scale({scale:.4f})">
    <path d="{WING_BOLD}" fill="#73f6de"/>
    <path d="{RIDGE_BOLD}" fill="#c5e6ff"/>
  </g>
</svg>
'''


def main() -> None:
    app = (HERE / "app-icon.svg").read_text(encoding="utf-8")
    maskable = (HERE / "app-icon-maskable.svg").read_text(encoding="utf-8")
    fav = favicon_svg()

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
    save_rgb(
        icon_1024,
        ROOT / "ios-wrapper" / "ios" / "App" / "App" / "Assets.xcassets" / "AppIcon.appiconset" / "AppIcon-512@2x.png",
    )
    print("Regenerated Soarcast icons from SVG masters.")


if __name__ == "__main__":
    main()
