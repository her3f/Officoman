# White Office identity

Use **White Office** for the suite and the launcher. Use each application’s Arabic spelling on Arabic surfaces and its Latin spelling on English surfaces. The [logo gallery](brand/preview.html) shows the five application marks and their meanings.

| Application | Arabic | English | Symbol | Stable ID |
|---|---|---|---|---|
| Documents | تنسيق | Tansiq | Blue page and fountain pen nib | `nib` |
| Presentations | مِنبر | Minbar | Orange presentation screen and play button | `podium` |
| Spreadsheets | خانات | Khanat | Green grid with a selected cell | `tally` |
| PDF reader | مصفوفة | Masfufa | Violet pages and bookmark | `sheaf` |
| Mail | بريد | Barid | Crimson folded envelope | `courier` |

Keep the kasra in **مِنبر**. Launcher search also accepts **منبر**.
Use stable IDs for binaries, package names, site routes, file associations and data directories.
Preserve previous install names in updater and detection metadata so existing installations continue to be found.

## Suite mark

The [White Office mark](brand/whiteoffice-mark.svg) forms a W from folded paper.
Its gradients run from deep navy `#021838` through teal `#009AA9` to turquoise `#03F1BA`.
The [horizontal logo](brand/whiteoffice-wordmark.svg) uses outlined Manrope lettering in navy `#10233C`.
Use the [white lettering](brand/whiteoffice-wordmark-white.svg) on dark backgrounds.
Use the W alone for the launcher, browser tab and tray. Keep the original proportions and transparency.

## Logo exports

The five 1024 × 1024 transparent PNG masters are in `apps/<id>/assets/app-icon/<id>-1024.png`.
They were created with generative assistance. Their SVG exports embed PNGs.
The suite mark and its lettering are vector paths. Edit the standalone W and the lettering group in the horizontal logo to update the suite.

```sh
python tools/make_icons.py
python tools/make_launcher_icon.py
python tools/build_docs.py
python tools/check_site.py
```

Both exporters need Pillow. The suite exporter also needs `resvg` on PATH. Use `--app nib` to export just Tansiq, for example.
The app exporter produces Windows ICO, macOS ICNS, Linux hicolor assets, 128 px launcher images and Android mipmaps for Barid.
The site builder copies 256 px images from the application directories.
Update Masfufa's `ATTRIBUTION.toml` hashes after changing its assets and verify with `cargo xtask assets`.
Make sure the provenance and licence of each new asset are recorded.

## Provenance

Retain upstream notices, author credits and historical references. The archived import tools
replace their destination trees and are unsuitable for regenerating logos or updating display names.
The historic name review below is separate from the current identity and provides no trademark clearance.

### Names considered and rejected

| Name | Why it was dropped |
|---|---|
| **Qirtas** (قرطاس) | An active Arabic publishing platform already ships under this name ([Qirtas App](https://techbullion.com/qirtas-app-unveils-ai-driven-ecosystem-to-modernize-the-4b-arabic-publishing-industry-at-web-summit-qatar-2026/)) — same category, Arabic documents. |
| **Vellum** | Long-established writing application. |
| **Waraq** | Published npm package and an existing GitHub project. |
| **Midad** (مداد) | Two shipping mobile apps already use it. |
| Anything `-craft` | That suffix *is* the White Office family naming. Using it would trade on their trademark pattern even with a different prefix. |

A search finding nothing is **not** trademark clearance. If this ever ships commercially,
run a real clearance and register the mark.

## Import record

The four upstream repositories were imported by `tools/rebrand.py` and the result was audited.

**Done**

- [x] `docs/brand/` deleted from all four trees (White Office wordmarks and logos).
- [x] Every app icon deleted and redrawn — PNG set, `.ico`, `.icns`, scalable SVG.
- [x] Bundle identifier `ai.storyteller.*` → `io.github.her3f.*` across desktop files,
      AppStream metainfo, Flatpak manifests, WiX, `Info.plist`, nfpm and `omastore.toml`.
- [x] Product names replaced in every casing that occurs — including the `Pdfcraft*` WiX
      identifiers, `Deckcraft`, and the all-caps constants.
- [x] Crate names, binaries, CLI namespaces and the `repository` field.
- [x] Site, store, Discord, YouTube, X and LinkedIn links now point at this project.
- [x] `LICENSE-MIT`, `LICENSE-APACHE` and `NOTICE` carried over with upstream copyright lines.
- [x] macOS DMG `.DS_Store` layout blobs regenerated, so the mounted volume no longer
      announces the upstream name in Finder.

**Left deliberately**

| Item | Why |
|---|---|
| `storytold/craft-libs`, `storytold/egui`, `storytold/craft-fonts`, `storytold/craft-i18n`, `storytold/winprint.rs` | Third-party git dependencies pinned by revision. Renaming them breaks dependency resolution. They are libraries, not product branding. |
| `craft-*` crate names inside the tree | Internal code identifiers of those dependencies. |
| Historical dev notes in `docs/` that mention sibling Crafting Apps | Records of how the upstream code evolved; they name other projects, they do not brand this one. |
| Test fixture fonts whose internal name table says `Podium Legacy` | Binary `.ttf` fixtures; rewriting a font's name table safely needs a font tool, and they are test-only. |
| `docs/brand/` under `apps/sheaf` | Recreated with **our** mark, because Masfufa's About dialog `include_bytes!`s it. The files are White Office's own artwork, not upstream's. |
