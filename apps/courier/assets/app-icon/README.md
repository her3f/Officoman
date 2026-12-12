# Barid app icon

<img src="hicolor/128x128/apps/io.github.her3f.courier.png" alt="Barid, a red folded envelope" width="128" height="128">

The Barid (بريد) icon is original artwork by White Office contributors, created with
generative assistance and licensed under MIT OR Apache-2.0. The transparent master is
[`courier-1024.png`](courier-1024.png). The `courier` filenames and `io.github.her3f.courier`
identifier stay stable across upgrades.

## Export the White Office icons

Update the 1024 x 1024 RGBA master and run this command from the White Office repository root
with Python 3 and Pillow installed.

```sh
python tools/make_icons.py --app courier
```

From the Barid workspace, `cargo xtask icon` and `packaging/icons.sh` use the same exporter.
Set `PYTHON` to the interpreter path if needed. A failed export leaves the PNG master intact.

| Platform | Export |
|---|---|
| Windows | `courier.ico` with sizes from 16 to 256 px |
| macOS | `courier.icns` and `courier-macos-512.png` |
| Linux and BSD | `hicolor/` PNGs from 16 to 512 px and an SVG containing the 512 px PNG |
| Android | `apps/courier-android/app/src/main/res/mipmap-*/ic_launcher.png` in five densities from mdpi to xxxhdpi |
| White Office Launcher | `apps/whiteoffice-launcher/assets/app-icons/courier.png` in the suite, copied from the 128 px export |

Run `python tools/build_docs.py` from the suite root to refresh the website's 256 px icon.
The Barid asset records are in [ATTRIBUTION.md](../../ATTRIBUTION.md).

## Archived Courier artwork

Martin Ball designed the original blue envelope and calendar. The Courier contributors
drew the [SVG](source/courier.svg) by hand under MIT OR Apache-2.0. Its five colour
variants and [palette generator](alternates/gen.py) remain in `alternates/`.

In a standalone Courier checkout outside the suite layout, `cargo xtask icon` uses
the original Rust SVG renderer. That command regenerates the legacy desktop icons,
including `courier-1024.png`. Use the White Office checkout to export Barid artwork.
