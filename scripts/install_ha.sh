#!/bin/sh
# Install the diagnostic integration from a trusted checkout; no ZIP.
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
config=${1:-/config}
src="$root/custom_components/ihidro_ha"
dest="$config/custom_components/ihidro_ha"
[ -d "$config" ] || { echo "HA configuration directory not found" >&2; exit 1; }
[ -f "$config/configuration.yaml" ] || { echo "Not a Home Assistant configuration directory" >&2; exit 1; }
if [ -e "$dest" ] || [ -L "$dest" ]; then
  echo "Existing ihidro_ha installation found. No files changed." >&2
  exit 1
fi
mkdir -p "$config/custom_components"
stage=$(mktemp -d "$config/custom_components/.ihidro_ha.XXXXXX")
trap 'rm -rf "$stage"' EXIT
trap 'exit 1' HUP INT TERM
mkdir "$stage/translations"
for file in __init__.py config_flow.py mobile_auth.py auth_response.py manifest.json strings.json translations/en.json translations/ro.json; do
  cp "$src/$file" "$stage/$file"
done
cp "$root/LICENSE" "$root/LICENSE.upstream" "$stage/"
chmod 755 "$stage" "$stage/translations"
# No overwrite; refuse if another installation appeared during staging.
[ ! -e "$dest" ] && [ ! -L "$dest" ] || { echo "Destination already exists" >&2; exit 1; }
mv "$stage" "$dest"
echo "Installed iHidro HA diagnostic. Restart Home Assistant manually."
