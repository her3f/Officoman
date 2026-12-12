#!/usr/bin/env bash
# Package Khanat from the committed 1024 px PNG. Requires Python 3 and Pillow.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
python3 "$ROOT/../../tools/make_icons.py" --app tally
