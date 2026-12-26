#!/usr/bin/env bash
# Two-pass loudnorm to -14 LUFS / TP -1.5: scripts/loudnorm.sh in.mp4 out.mp4
set -euo pipefail
IN="${1:?usage: loudnorm.sh in.mp4 out.mp4}"; OUT="${2:?usage: loudnorm.sh in.mp4 out.mp4}"
MEASURED=$(ffmpeg -hide_banner -i "$IN" -vn -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{$/,/^}$/p')
get(){ echo "$MEASURED" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -y -hide_banner -i "$IN" -c:v copy \
  -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(get input_i):measured_TP=$(get input_tp):measured_LRA=$(get input_lra):measured_thresh=$(get input_thresh):offset=$(get target_offset):linear=true,aresample=48000" \
  -c:a aac -b:a 192k "$OUT"
echo "Loudnorm done: $OUT (-14 LUFS target)"
