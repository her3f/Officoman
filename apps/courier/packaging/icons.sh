#!/usr/bin/env bash
# In White Office, xtask runs tools/make_icons.py --app courier from the suite root.
# Edit assets/app-icon/courier-1024.png, then run this with Python 3 and Pillow
# installed. Set PYTHON to select a specific interpreter. A standalone Courier
# checkout keeps the original Rust SVG renderer. Builds use the committed exports.
#
#   packaging/icons.sh
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
cargo run --locked -q -p xtask -- icon
