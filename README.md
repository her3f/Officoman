<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="brand/whiteoffice-wordmark-white.svg">
    <img src="brand/whiteoffice-wordmark.svg" alt="White Office" width="300">
  </picture>
  <p><strong>Five office tools. One suite.</strong></p>
</div>

---

**White Office** is a suite of five standalone Rust applications for documents, spreadsheets,
presentations, PDFs, and email and scheduling.

> [!IMPORTANT]
> **Status: early desktop builds.** The download page lists packaged releases. Source updates
> become releases after the builds are verified and packaged. Keep backups of important files
> when trying a new version, including Barid mailboxes.

## The apps

| | App | Role | Files |
|:-:|---|---|---|
| <img src="apps/nib/assets/app-icon/hicolor/64x64/apps/io.github.her3f.nib.png" width="28" alt=""> | **[تنسيق · Tansiq](apps/nib)** | Word processing and documents | `.docx`, `.doc`, `.odt`, `.rtf`, `.md`, `.tex` |
| <img src="apps/tally/assets/app-icon/hicolor/64x64/apps/io.github.her3f.tally.png" width="28" alt=""> | **[خانات · Khanat](apps/tally)** | Spreadsheets and data | `.xlsx`, `.xls` |
| <img src="apps/podium/assets/app-icon/hicolor/64x64/apps/io.github.her3f.podium.png" width="28" alt=""> | **[مِنبر · Minbar](apps/podium)** | Presentations and slide shows | `.pptx`, PDF/PNG/JPEG export |
| <img src="apps/sheaf/assets/app-icon/hicolor/64x64/apps/io.github.her3f.sheaf.png" width="28" alt=""> | **[مصفوفة · Masfufa](apps/sheaf)** | Reading, organizing and protecting PDFs | PDF |
| <img src="apps/courier/assets/app-icon/hicolor/64x64/apps/io.github.her3f.courier.png" width="28" alt=""> | **[بريد · Barid](apps/courier)** | Email, calendar, contacts and tasks | `.courier`, `.eml`, `.ics`, `.vcf` |

[View the five app logos and their Arabic names](brand/preview.html)

### The launcher

[`apps/whiteoffice-launcher`](apps/whiteoffice-launcher) lists the five apps, installs the build
for your machine, and keeps it up to date. The production launcher reads `release_info.json`
from `https://whiteoffice.whitebearom.com/dl/` and verifies each package against its SHA-256 hash.

```sh
cd apps/whiteoffice-launcher
WHITEOFFICE_LAUNCHER_MIRROR=https://whiteoffice.whitebearom.com/dl/ cargo build --locked --release -p whiteoffice-launcher
```

## The website

The public site is generated in [`docs/`](docs).

**<https://whiteoffice.whitebearom.com>**

| Page | What it covers |
|---|---|
| [Home](docs/index.html) | White Office and its five apps |
| [Apps](docs/apps/index.html) | One page per app with its features and file formats |
| [Downloads](docs/download.html) | Launcher and individual apps, filtered by operating system |

The static site has no npm dependencies. Python 3.11 or newer builds eight pages in
both English and Arabic (16 pages).

```sh
python tools/build_docs.py
python tools/check_site.py
python -m unittest discover -s tools -p test_site.py -v
python -X utf8 -m unittest discover -s tools -p test_site_localization.py -v
node --test tools/test_site_ui.cjs
python -m http.server 8765 --bind 127.0.0.1 --directory docs
```

Open `http://127.0.0.1:8765/ar/index.html` for the Arabic preview or `/` for English.
Edit the shared shell and build in `tools/site_builder.py`, page layouts in
`tools/site_design.py`, illustrative document artwork in `tools/site_previews.py`,
app descriptions in `tools/build_docs.py`, and CSS/JavaScript in `tools/site/`;
files under `docs/` are generated. The generator leaves application
READMEs untouched. No build or preview command publishes the site.

The website pairs the White Office folded W with navy type and teal controls.
The original hero illustration in `tools/site/fold.webp` is listed in
`tools/site/BRAND-ASSETS.json`. Readex Pro (Arabic) and Manrope
(English) are bundled locally in `tools/site/fonts/` and copied into the site.
Their OFL-1.1 licence files, source URLs and SHA-256 hashes are included alongside
the fonts. App icons retain their individual colours.

The home page links the five floating icons to the apps and includes a keyboard-accessible
explorer and FAQ. The catalog and product pages share illustrated work samples styled in
`tools/site/previews.css`. The download page reads platform availability and package sizes
from the release catalog. The samples are labelled as illustrations.
Layouts adapt to mobile screens and RTL, and animation respects reduced-motion settings.
The existing static generation keeps every route available without a client framework.

Public pages use a compact footer and the original White Bear company logo, recorded
in `tools/site/BRAND-ASSETS.json`. Product navigation links to the public website;
source-repository promotions are omitted from the site and app interfaces.

Arabic is available at `ar/index.html`. Every page has a language switch to its
equivalent page, and navigation stays in the selected language. Update shared
translations in `tools/site/ar.json` and the current interface text in
`tools/site/ar-ui.json`. The build rejects untranslated prose, translates social
metadata and accessibility labels, and generates both languages automatically.
Arabic layout, download status messages and keyboard tab navigation support RTL.

Download metadata is tracked in `tools/site/releases.json`, so a clean checkout renders
the same links without local packages. After packaging new releases, run
`python tools/build_docs.py --refresh-releases`, review the catalog, and publish the
matching artifacts, `release_info.json`, and `SHA256SUMS.txt` to the project's `/dl/` mirror
before deploying the site. Download links always use the mirror's absolute URL. The catalog
selects the latest packaged version for each app.

## Repository layout

```
apps/nib/        Tansiq — documents          (own Cargo workspace)
apps/tally/      Khanat — spreadsheets     (own Cargo workspace)
apps/podium/     Minbar — presentations   (own Cargo workspace)
apps/sheaf/      Masfufa — PDF              (own Cargo workspace)
apps/courier/    Barid — email, calendar, contacts and tasks
apps/whiteoffice-launcher/   Launcher - installs and updates the suite
brand/           White Office marks, palette, logo gallery
docs/            The generated website
tools/           The scripts that produced this tree
NOTICE           Upstream attribution — required, read it
```

Each app is an independent Rust workspace with its own `Cargo.toml`, its own releases and its
own packaging. Building one does not build the others.

## Building

You need a Rust toolchain (`rustup`, stable):

```sh
cd apps/podium
cargo build --locked --release
cargo test --locked --workspace
```

Repeat for `apps/nib`, `apps/tally`, `apps/sheaf` and `apps/courier`. Each workspace includes
a desktop binary and its CLI. The launcher build is shown above.

### Windows x64 builds

The Windows builds in `dist/` were produced with the **MinGW-w64** toolchain rather than MSVC,
because the machine that built them has no Visual Studio C++ build tools. Both scripts are in
[`tools/`](tools):

```sh
pwsh -File tools/build_windows.ps1     # locked release builds for all five apps and the launcher
pwsh -File tools/package_all.ps1       # portable folders and zips in dist/
```

The zips are self-contained — no runtime DLLs to copy, nothing to install, delete the folder to
uninstall. They are **unsigned**, so Windows SmartScreen warns on first run.

`dist/` is git-ignored. Publish verified artifacts through the configured download mirror.

## How this tree was made

These scripts document the original import and branding process.

| Script | What it does |
|---|---|
| [`tools/rebrand.py`](tools/rebrand.py) | Copies each upstream repo into `apps/<name>`, renames every product name, moves bundle identifiers to `io.github.her3f.*`, rewrites links, removes the upstream brand assets |
| [`tools/make_icons.py`](tools/make_icons.py) | Packages five app logos for the desktop, the launcher and Barid for Android |
| [`tools/build_docs.py`](tools/build_docs.py) | Generates the website from app descriptions, templates and a tracked release catalog |

For future upgrades, prepare the upstream changes in a separate working directory and merge
them into the existing app. The original rebrand scripts replace the destination app trees.

## Where this comes from

Tansiq, Khanat, Minbar, Masfufa, and the launcher are adapted from [Storytold's projects](https://github.com/storytold).
Barid is adapted from [MailCraft](https://github.com/UCSLabs/mailcraft). Upstream credits and
license texts are in each application's files and the repository [NOTICE](NOTICE).

## License

Dual-licensed under [MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE), at your option.

Copyright (c) 2026 her3f and the White Office contributors. See the application license files
for upstream copyright notices.

The White Office name, wordmark and marks under `brand/` are this project's own.
