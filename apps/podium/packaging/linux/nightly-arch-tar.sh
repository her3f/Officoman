#!/usr/bin/env bash
# Stage the Podium Nightly-only handoff for the Arch packager.
set -euo pipefail

here="$(cd "$(dirname "$0")" && pwd)"
source_tree="$1"
work="$2"
destination="$3"
basename="$4"
stage="$work/$basename"

mkdir -p "$work"
cp -R "$source_tree" "$stage"
mkdir "$stage/bin/.podium-nightly"
mv "$stage/bin/podium" "$stage/bin/.podium-nightly/podium-bin"
cp "$here/nightly-package-launch.sh" "$stage/bin/podium"
chmod 755 "$stage/bin/podium"
tar -C "$work" -czf "$destination/$basename.tar.gz" "$basename"
echo "wrote $destination/$basename.tar.gz"
