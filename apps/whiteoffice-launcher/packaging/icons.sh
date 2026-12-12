#!/usr/bin/env bash
# Export the launcher and tray icons from the suite's vector mark.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
exec "${PYTHON:-python3}" "$ROOT/../../tools/make_launcher_icon.py"
