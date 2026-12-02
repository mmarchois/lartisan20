#!/bin/sh
# Exporte le visuel « Lumo dans Zepros Bâti » en PNG avec Chrome sans interface.
# Usage : sh scripts/social/zepros-lumo/export.sh
cd "$(dirname "$0")"
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
mkdir -p png
"$CHROME" --headless=new --disable-gpu --hide-scrollbars --allow-file-access-from-files \
  --force-device-scale-factor=1 --virtual-time-budget=3000 \
  --run-all-compositor-stages-before-draw \
  --window-size=1080,1350 --screenshot="$PWD/png/lumo-zepros-bati.png" "file://$PWD/visuel.html" 2>/dev/null
ls -l png
