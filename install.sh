#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_ROOT="$SCRIPT_DIR/skills"

TARGETS=(
  "$HOME/.gemini/config/skills"
  "$HOME/.claude/skills"
)

if [ -d "$HOME/.t3/userdata/providers/antigravity" ]; then
  for dir in "$HOME/.t3/userdata/providers/antigravity"/*; do
    if [ -d "$dir" ]; then
      TARGETS+=("$dir/config/skills")
    fi
  done
fi

for target in "${TARGETS[@]}"; do
  mkdir -p "$target"
  for skill in "$SKILLS_ROOT"/*; do
    [ -d "$skill" ] || continue
    name="$(basename "$skill")"
    ln -sfn "$skill" "$target/$name"
  done
  echo "Linked skills into $target"
done
