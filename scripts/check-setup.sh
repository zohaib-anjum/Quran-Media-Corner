#!/usr/bin/env bash
# Quran Media Corner setup check (Linux/macOS). Read-only.
set -u
ok()   { printf 'OK      %s\n' "$1"; }
miss() { printf 'MISSING %s\n' "$1"; }
for c in ffmpeg ffprobe node npm python3 git; do
  command -v "$c" >/dev/null 2>&1 && ok "$c $($c --version 2>/dev/null | head -1)" || miss "$c"
done
for c in magick convert inkscape piper; do
  command -v "$c" >/dev/null 2>&1 && ok "$c" || miss "$c (optional/Boss-PC)"
done
PY=".venv/bin/python"; [ -x "$PY" ] || PY="python3"
"$PY" - <<'EOF'
import importlib
for m in ["PIL","numpy","pydub","moviepy","edge_tts","faster_whisper"]:
    try:
        mod = importlib.import_module(m)
        print(f"OK      python:{m} {getattr(mod,'__version__','')}")
    except Exception:
        print(f"MISSING python:{m}  (pip install -r requirements.txt in .venv)")
EOF
fc-list 2>/dev/null | grep -qi "Jameel Noori Nastaleeq" && ok "font Jameel Noori Nastaleeq" || miss "font Jameel Noori Nastaleeq"
fc-list 2>/dev/null | grep -qiE "KFGQPC|Uthmanic.*HAFS|qpc-hafs" && ok "font KFGQPC Uthmanic HAFS" || miss "font KFGQPC Uthmanic HAFS (label substitute)"
echo "Editions: LOCKED ar-indopak / en-abdel-haleem (breakdown quran-uthmani/en.sahih/en.muyassar = Boss ruling pending, do not switch)"
echo "Excluded: OpenMontage, MotionClone, OpenMotion. auto-editor skipped on recitations."
