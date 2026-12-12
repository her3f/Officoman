<p align="center">
  <img src="assets/app-icon/hicolor/128x128/apps/io.github.her3f.podium.png" width="88" height="88" alt="Minbar">
</p>

<h1 align="center">Minbar · <span lang="ar" dir="rtl">مِنبر</span></h1>

<p align="center"><b>Build the deck. Then present it.</b></p>

<p align="center">Part of <a href="../../">White Office</a>, an office suite.</p>

---

Slide masters, layouts, shapes, charts, transitions and animations — with a full-screen presenter view and PDF export.

## What it does

| Area | Highlights |
|---|---|
| **Slides** | Masters, eleven layouts, themes, sections, speaker notes and comments. |
| **Drawing** | 150+ preset shapes, glued connectors, freeform, merge shapes, gradient fills. |
| **Content** | Pictures, tables, charts, SmartArt, audio and video. |
| **Presenting** | Transitions including Morph, motion paths, presenter view, pen, rehearse timings. |
| **Export** | PDF, PNG, JPEG, animated GIF and outlines. |
| **Automation** | 200+ commands, a CLI, a JSON control channel and an MCP server. |

**Files:** Native `.podium` and PowerPoint `.pptx`, `.potx` and `.ppsx` read and write. Legacy `.ppt`, `.pot` and `.pps` import. PDF, PNG, JPEG and GIF export.

## Building

This app is a Rust workspace. From this directory:

```sh
cargo build --release
cargo test --workspace
```

The desktop app and the CLI are the `podium` and `podium-cli` packages.
A WebAssembly build of the web front end is published as a separate artifact.

## Provenance and licence

Minbar is a modified fork of [DeckCraft 0.20.0](https://github.com/storytold/deckcraft/tree/v0.20.0),
copyright (c) 2026 the White Office Team and the Podium contributors. The MIT and Apache 2.0
licences are included with the source. See the [NOTICE](NOTICE) and [attribution](ATTRIBUTION.md)
for upstream material and the repository [brand documentation](../../BRAND.md) for White Office.
