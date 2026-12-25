#!/usr/bin/env bash
# Install MASJAVAS Channel Makeover: buat venv lokal + Pillow untuk tools.
set -euo pipefail
cd "$(dirname "$0")"
if python3 -c "import PIL" 2>/dev/null; then
  PY=python3
else
  python3 -m venv .venv
  .venv/bin/pip install -r requirements.txt
  PY=.venv/bin/python
fi
$PY tools/keyword_counter.py keyword "acoustic chill english, faded melody"
echo "Siap. Baca AGENTS.md lalu kerjakan skill 01 sampai 07 berurutan."
echo "Python untuk tools: $PY"
