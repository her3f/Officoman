#!/usr/bin/env python3
"""Export the White Office mark and outlined wordmark. Requires resvg and Pillow."""
from __future__ import annotations

from pathlib import Path
import re
import shutil
import subprocess

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BRAND = ROOT / "brand"
LAUNCHER = ROOT / "apps/whiteoffice-launcher"
TRAY = LAUNCHER / "docs/brand"
ICONS = LAUNCHER / "assets/app-icon"
HICOLOR = ICONS / "hicolor"
ID = "io.github.her3f.whiteoffice-launcher"
SIZES = (16, 24, 32, 48, 64, 128, 256, 512)


def render(svg: Path, width: int, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["resvg", "--skip-system-fonts", "-w", str(width), str(svg), str(dest)], check=True)


def vectors() -> None:
    mark = (BRAND / "whiteoffice-mark.svg").read_text(encoding="utf-8")
    wordmark = BRAND / "whiteoffice-wordmark.svg"
    # The outlined lettering remains editable in the horizontal lockup. Refresh
    # the emblem from the standalone source so every copy uses the same folds.
    text = wordmark.read_text(encoding="utf-8")
    lettering = text[text.index('<g id="lettering"'):text.rindex("</svg>")].strip()
    drawing = mark[mark.index("<defs>"):mark.rindex("</svg>")].strip()
    lockup = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 270 72" width="270" height="72" '
        'role="img" aria-labelledby="whiteoffice-title">\n'
        '  <title id="whiteoffice-title">White Office</title>\n'
        '  <g transform="translate(2 2) scale(0.04619565)">\n'
        f'  {drawing}\n  </g>\n  {lettering}\n</svg>\n'
    )
    wordmark.write_bytes(lockup.encode())
    dark = lockup.replace("#10233c", "#ffffff")
    (BRAND / "whiteoffice-wordmark-white.svg").write_bytes(dark.encode())
    for directory in (TRAY, ROOT / "apps/sheaf/docs/brand"):
        (directory / "whiteoffice-logo.svg").write_bytes(lockup.encode())
        (directory / "whiteoffice-logo-white.svg").write_bytes(dark.encode())
        (directory / "whiteoffice-mark.svg").write_bytes(mark.encode())

    template = re.sub(r"<defs>.*?</defs>\s*", "", mark, flags=re.S)
    template = re.sub(r'fill="url\(#[^)]+\)"', 'fill="#000000"', template)
    (TRAY / "whiteoffice-mark-black.svg").write_bytes(template.encode())
    (ICONS / "whiteoffice-launcher.svg").write_bytes(mark.encode())
    scalable = HICOLOR / "scalable/apps" / f"{ID}.svg"
    scalable.parent.mkdir(parents=True, exist_ok=True)
    scalable.write_bytes(mark.encode())


def main() -> None:
    if not shutil.which("resvg"):
        raise SystemExit("Install resvg and put it on PATH before exporting the suite icons.")
    vectors()
    mark = BRAND / "whiteoffice-mark.svg"
    master = ICONS / "whiteoffice-launcher-1024.png"
    render(mark, 1024, master)
    for size in SIZES:
        render(mark, size, HICOLOR / f"{size}x{size}/apps" / f"{ID}.png")
    with Image.open(master) as icon:
        icon.save(ICONS / "whiteoffice-launcher.ico", sizes=[(n, n) for n in SIZES if n <= 256])
        icon.save(ICONS / "whiteoffice-launcher.icns")
    shutil.copyfile(HICOLOR / "64x64/apps" / f"{ID}.png", TRAY / "whiteoffice-mark-64.png")
    render(TRAY / "whiteoffice-mark-black.svg", 44, TRAY / "whiteoffice-mark-black-44.png")
    shutil.copyfile(TRAY / "whiteoffice-mark-black-44.png", TRAY / "whiteoffice-mark-black-44-rgba.png")
    render(TRAY / "whiteoffice-logo-white.svg", 1080, TRAY / "whiteoffice-logo-white.png")
    print("Exported White Office wordmarks, launcher and tray icons.")


if __name__ == "__main__":
    main()
