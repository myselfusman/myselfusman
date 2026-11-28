#!/usr/bin/env bash
# Regenerate all SVGs in ../assets from the scripts in this folder.
set -euo pipefail
cd "$(dirname "$0")"
python3 -I gen.py icons ../assets        # header, stats, footer, buttons
python3 -I sections.py icons9 ../assets  # dark section panels and project cards
echo "Done. Preview: python3 -I render.py ../README.md /tmp/preview.html"
