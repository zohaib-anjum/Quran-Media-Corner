# Scripts

| Script | Purpose |
|---|---|
| `check.sh` | HyperFrames lint (incl. unmounted templates) + check gate |
| `render.sh` | lint → render composition `-q delivery -f 30` → ffprobe verify |
| `loudnorm.sh` | FFmpeg two-pass loudnorm to -14 LUFS, TP -1.5, 48kHz |
| `frame-check.py` | probe dimensions/duration + contact sheet / image sizes |

All scripts set private HyperFrames cache dirs; renders/masters stay git-ignored.
