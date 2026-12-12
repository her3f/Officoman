# Masfufa app icon

<img src="hicolor/128x128/apps/io.github.her3f.sheaf.png" width="128" height="128" alt="Masfufa, purple pages with a white bookmark">

The transparent logo master is `sheaf-1024.png`. The file stem and the application ID
`io.github.her3f.sheaf` are stable so existing installations can find their icons.

From the suite root, run `python tools/make_icons.py --app sheaf` with Pillow installed.
It exports Windows ICO, macOS ICNS, Linux PNG and SVG, and the launcher icon.
SVG files embed PNG data. Regenerate the website with `python tools/build_docs.py`.

The PDF document image is separate. Windows uses resource 1 for the app and
resource 2 for PDF associations. The document outline is adapted from Lucide
file-text 1.49.0. See [LICENSE-document.txt](LICENSE-document.txt).

Run `packaging/icons.sh` to also export the document icon with resvg.
After editing assets, update the hashes in `ATTRIBUTION.toml` and run `cargo xtask assets --write`.
