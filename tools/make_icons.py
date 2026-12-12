#!/usr/bin/env python3
"""Package White Office logo masters for desktop, Android and launcher builds."""
from __future__ import annotations

import argparse
from base64 import b64encode
from pathlib import Path
from shutil import copyfile

from PIL import Image

APPS = Path(__file__).resolve().parents[1] / "apps"
NAMES = {"nib": "Tansiq", "podium": "Minbar", "tally": "Khanat", "sheaf": "Masfufa", "courier": "Barid"}
SIZES = (16, 24, 32, 48, 64, 128, 256, 512)
ANDROID_SIZES = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}


def svg_image(title: str, png: Path, size: int) -> bytes:
    """Self-contained SVG for consumers that expect this filename and format."""
    data = b64encode(png.read_bytes()).decode("ascii")
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'viewBox="0 0 {size} {size}" width="{size}" height="{size}">\n'
        f'  <title>{title}</title>\n'
        f'  <image width="{size}" height="{size}" xlink:href="data:image/png;base64,{data}"/>\n'
        '</svg>\n'
    ).encode("ascii")


def package(slug: str) -> None:
    root = APPS / slug / "assets" / "app-icon"
    master = root / f"{slug}-1024.png"
    app_id = f"io.github.her3f.{slug}"
    frames = {}
    with Image.open(master) as logo:
        if logo.size != (1024, 1024) or logo.mode != "RGBA":
            raise ValueError(f"Expected a 1024 px RGBA master at {master}")
        for size in SIZES:
            frame = root / "hicolor" / f"{size}x{size}" / "apps" / f"{app_id}.png"
            frame.parent.mkdir(parents=True, exist_ok=True)
            logo.resize((size, size), Image.Resampling.LANCZOS).save(frame)
            frames[size] = frame
        logo.save(root / f"{slug}.ico", sizes=[(n, n) for n in SIZES if n <= 256])
        logo.save(root / f"{slug}.icns")
        if slug == "courier":
            resources = APPS / slug / "apps/courier-android/app/src/main/res"
            for density, size in ANDROID_SIZES.items():
                target = resources / f"mipmap-{density}" / "ic_launcher.png"
                target.parent.mkdir(parents=True, exist_ok=True)
                logo.resize((size, size), Image.Resampling.LANCZOS).save(target)

    scalable = root / "hicolor" / "scalable" / "apps" / f"{app_id}.svg"
    scalable.parent.mkdir(parents=True, exist_ok=True)
    scalable.write_bytes(svg_image(NAMES[slug], frames[512], 512))
    if slug in {"nib", "tally", "sheaf"}:
        copyfile(scalable, root / f"{slug}.svg")
    if slug in {"nib", "tally", "courier"}:
        copyfile(frames[512], root / f"{slug}-macos-512.png")
    if slug == "sheaf":
        (root / "sheaf-small.svg").write_bytes(svg_image(NAMES[slug], frames[128], 128))
    if slug == "podium":
        for src in (master, root / "podium.ico", root / "podium.icns"):
            copyfile(src, root / f"podium-nightly{src.suffix}")

    copyfile(frames[128], APPS / "whiteoffice-launcher" / "assets" / "app-icons" / f"{slug}.png")
    print(f"Packaged {NAMES[slug]} ({slug})")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--app", choices=NAMES, help="Package just this app's logo")
    args = parser.parse_args()
    for app in ([args.app] if args.app else NAMES):
        package(app)
