# macOS DMG window

Finder shows the app icon and the `Applications` link side by side on a 660 x 400 pt background
when the DMG opens. The launcher uses `package.sh` to copy these files into the image.
CI builds the DMG with `hdiutil create -srcfolder` without running Finder or installing extra tools.

| File | What |
|---|---|
| `background.svg` | The teal panel links to the [White Office W](../../../docs/brand/whiteoffice-mark.svg) in full colour. The White Office Launcher title uses [Manrope](../../../../../tools/site/fonts/manrope-OFL.txt), with Geist Mono for the app count and Inter for the install hint. All lettering is outlined. |
| `background.tiff` | The background at 1x (660 x 400 px, 72 dpi) and 2x (1320 x 800 px, 144 dpi) in one HiDPI TIFF (256-colour palette, Deflate, sRGB). Goes to `.background/background.tiff`. |
| `dmg-layout.DS_Store` | Finder uses these settings for the window size, 128 pt icons, White Office Launcher.app at (326, 205), `Applications` at (574, 205), and the background. The packaging script copies the file to `.DS_Store` in the image. |
| `generate.py` | Writes `background.tiff` and `dmg-layout.DS_Store` from the SVG and the layout above. |

## The volume name has no version

The mounted volume is called `White Office Launcher`. Finder resolves the background through an alias
that includes the volume name. If the name changes, the window keeps its size and icon positions
but loses its background. The DMG file name (`whiteoffice-launcher-<version>-macos-<arch>.dmg`) still carries the
version.

## Rules

- **Finder draws the icon labels in black in light and dark mode** when a window has a background,
  so the area under both icons stays light.
- **Keep the icon boxes clear.** Artwork stays at least 10 pt away from each 128 pt icon box and
  the label strip under it.

## Regenerate

After changing `background.svg`, the linked W or a layout constant in `generate.py`, run these commands
from the launcher root with `resvg` on your path.

```sh
pip install 'pillow>=12' ds_store==1.3.3 mac_alias==2.2.3
python3 packaging/macos/dmg/generate.py
```

The SVG renders without installed fonts. Convert any new text to paths and update the outlined
app count if the [catalog](../../../crates/core/catalog.toml) changes. The generator writes
`dmg-layout.DS_Store` from scratch with a background alias containing just the volume name and
`/.background/background.tiff`. The 660 x 432 pt window includes Finder's 32 pt title bar and a
660 x 400 pt content area.
