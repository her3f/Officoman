# White Office Launcher icon

The folded W comes from the [suite mark](../../../../brand/whiteoffice-mark.svg).
The [brand files](../../docs/brand/) include a full-colour tray icon, a monochrome macOS template and the horizontal wordmark for each theme.

## Exports

- `whiteoffice-launcher.svg` and the scalable hicolor icon contain the original vector paths.
- `whiteoffice-launcher-1024.png` is the transparent master for the macOS ICNS and Windows ICO files.
- `hicolor/` contains Linux icon theme images from 16 to 512 pixels.

## Regenerate

Run `python tools/make_launcher_icon.py` from the suite root, or run `bash packaging/icons.sh` from the launcher workspace.
The exporter needs Python, Pillow and `resvg` on PATH. The compiled apps use the checked-in results.

See [brand terms](../../docs/brand/LICENSE-brand.txt) and [attribution](../../ATTRIBUTION.md).
