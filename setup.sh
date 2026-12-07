#!/bin/bash
# Installs Claude memory notes for this project on a new machine.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
# Claude keys memory by the folder it is opened from: every non-alphanumeric character becomes '-'.
KEY="$(printf '%s' "$HERE" | LC_ALL=C sed 's#[^A-Za-z0-9]#-#g')"
DEST="$HOME/.claude/projects/$KEY/memory"
mkdir -p "$DEST"
for f in "$HERE"/claude-memory/*.md; do
  [ -e "$DEST/$(basename "$f")" ] || cp "$f" "$DEST/"
done
touch "$DEST/MEMORY.md"
for f in "$HERE"/claude-memory/*.md; do
  n="$(basename "$f")"; grep -q "($n)" "$DEST/MEMORY.md" || \
  echo "- [$(grep -m1 '^name:' "$f" | cut -d' ' -f2)]($n) — $(grep -m1 '^description:' "$f" | cut -d' ' -f2-)" >> "$DEST/MEMORY.md"
done
echo "Memory installed in $DEST"
python3 "$HERE/toolkit/check_setup.py"
