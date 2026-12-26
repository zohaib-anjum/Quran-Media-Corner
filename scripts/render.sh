#!/usr/bin/env bash
# Render a composition: scripts/render.sh compositions/<file>.html [output.mp4] [draft|delivery]
set -euo pipefail
cd "$(dirname "$0")/.."
COMP="${1:?usage: render.sh compositions/<file>.html [output.mp4] [quality]}"
OUT="${2:-renders/$(basename "$COMP" .html).mp4}"
QUALITY="${3:-delivery}"
export HYPERFRAMES_CACHE_DIR="${HYPERFRAMES_CACHE_DIR:-$HOME/workspace/.hyperframes-cache}"
export HYPERFRAMES_EXTRACT_CACHE_DIR="${HYPERFRAMES_EXTRACT_CACHE_DIR:-$HOME/workspace/.hyperframes-frames}"
mkdir -p "$(dirname "$OUT")"
npx --yes hyperframes@0.10.75 lint
npx --yes hyperframes@0.10.75 render --composition "$COMP" --output "$OUT" -q "$QUALITY" -f 30
echo "Rendered: $OUT"
ffprobe -v error -show_entries stream=width,height,r_frame_rate -show_entries format=duration -of default=noprint_wrappers=1 "$OUT"
