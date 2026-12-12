# Khanat app icon

<img src="hicolor/128x128/apps/io.github.her3f.tally.png" width="128" height="128" alt="Khanat, a green spreadsheet with a highlighted cell">

The transparent logo master is `tally-1024.png`. The file stem and the application ID
`io.github.her3f.tally` are stable so existing installations can find their icons.

From the suite root, run `python tools/make_icons.py --app tally` with Pillow installed.
It exports Windows ICO, macOS ICNS, Linux PNG and SVG, and the launcher icon.
SVG files embed PNG data. Regenerate the website with `python tools/build_docs.py`.
