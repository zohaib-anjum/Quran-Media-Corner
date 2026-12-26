# Tools — versions & commands

Verified locally 2026-12-27. Re-verify before relying on a version.

| Tool | Version | Role |
|---|---|---|
| HyperFrames | 0.10.75 (pinned) | HTML/CSS/GSAP → frame capture → MP4 |
| Tailwind CSS | 4.x (browser runtime in compositions) | utility styling, `@theme` tokens |
| Node.js | v24.22.1 (≥22 required), npm/npx 10.9.4 | runtime for HyperFrames/Remotion |
| Python + Pillow | 3.12.3 / 10.2.0, libraqm 0.10.1 | carousels, thumbnails, frame checks |
| FFmpeg/ffprobe | 9.1 | loudnorm, encode, probe, frame extract |
| Remotion | 4.0.290 | React video alternative |
| GSAP | 3.15.0 (CDN, pinned in compositions) | timelines, easing, stagger |

## HyperFrames

```bash
export HYPERFRAMES_CACHE_DIR="$HOME/workspace/.hyperframes-cache"
export HYPERFRAMES_EXTRACT_CACHE_DIR="$HOME/workspace/.hyperframes-frames"
npx hyperframes@0.10.75 doctor          # toolchain check
npx hyperframes@0.10.75 init my-video --non-interactive --tailwind --resolution portrait-4k
npx hyperframes@0.10.75 lint            # structure (pass directory)
npx hyperframes@0.10.75 check           # lint + runtime/overflow/contrast audit
npx hyperframes@0.10.75 preview         # live preview (long-lived server)
npx hyperframes@0.10.75 render --composition compositions/<file>.html --output renders/<name>.mp4 -q delivery -f 30
npx hyperframes@0.10.75 add --list      # transition/block catalog
npx hyperframes@0.10.75 docs <topic>    # data-attributes|compositions|audio|gsap|rendering
```

Doctor fixes: Chrome refused if `~/.cache` group-writable →
`chmod go-w ~/.cache` + parents, or private `HYPERFRAMES_CACHE_DIR`.
Frames cache off `/tmp` for 4K. Low RAM: short scenes, draft first.

## Tailwind v4

CSS-first `@theme` tokens; arbitrary px values for 4K canvas (root 16px does
not scale); responsive variants are viewport-based — use fixed/container
sizes in compositions; RTL logical utilities `ms/me/ps/pe/start/end`;
hard-code dark palette, do not rely on `dark:` in headless Chrome.

## Node.js

ESM (`"type": "module"`), `node:` import prefix, anchor paths to
`import.meta.dirname` not cwd, `spawn`/`execFile` without shell for FFmpeg,
never shell-interpolate Arabic filenames. `npm ci` over `install`; pin
`npx hyperframes@0.10.75`; lockfile is truth. `--max-old-space-size` for 4K.

## Python + Pillow

Arabic: raqm layout, `direction="rtl", language="ar"`, never pre-reverse or
reshaper (double-shaping breaks joining). Measure `textbbox` (no `fill`
kwarg) before drawing; assert inside safe margins. `pathlib` paths,
explicit `encoding="utf-8"`, `json.dump(..., ensure_ascii=False)` for Arabic
packs, subprocess list args + `check=True`. Venv per project; do not pip
into externally-managed system Python.

## FFmpeg

```bash
ffmpeg -i in.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null -   # pass 1 measure
# pass 2 with measured_* values + aresample=48000 (see scripts/loudnorm.sh)
ffprobe -v error -show_entries stream=width,height,r_frame_rate -of csv in.mp4
ffmpeg -i in.mp4 -vf "fps=1,scale=540:-1,tile=4x4" contact.jpg   # frame check
```

## Remotion

```bash
npx remotion render <entry> <composition-id> out.mp4 --codec=h264
npx remotion studio   # preview
```

Same locked sizes/palette/motion as HyperFrames; label renderer per video.

## Boss breakdown applied 2026-12-27

Full record: `docs/SETUP-BREAKDOWN.md` (checklists: `requirements.txt`,
`package.json` `quranSetupChecklist`, `scripts/check-setup.sh|.ps1`).

- Engines: Remotion, Video Shotcraft (transitions), HyperFrames,
  Motion Skills (calm pacing), Motion Canvas.
- Audio: FFmpeg **-14 LUFS, 48 kHz stereo AAC 192 kbps**; Whisper word
  timestamps → UTF-8 SRT (locally faster-whisper in `.venv`);
  edge-tts / Kokoro-82M / Piper, narrator Charon for C03;
  **auto-editor skipped on recitations**.
- Graphics: ImageMagick, Inkscape, Lucide (2,181 SVGs, one library per
  frame, never over Quranic text), Canva, Drive 4K masters. SEO: vidIQ.
- Languages: TS/TSX, JS, Python, HTML5, CSS3 (RTL, Nastaleeq lh 1.6–1.9),
  SVG (geometric watermarks, golden glow rings), JSON, SRT.
- Libraries: React, Tailwind, Pillow, pydub (50 ms RMS dip ayah alignment),
  MoviePy, NumPy, lucide-react.
- Fonts: KFGQPC Uthmanic HAFS `qpc-hafs.ttf` (missing locally, label
  substitute), Jameel Noori Nastaleeq (installed).
- **Excluded: OpenMontage, MotionClone, OpenMotion.**
- **Edition conflict:** breakdown `quran-uthmani`/`en.sahih`/`en.muyassar`
  vs locked `ar-indopak`/`en-abdel-haleem` — Boss ruling pending, locked
  set stays, never silently switch.
- Local venv `.venv`: pydub 0.25.1, moviepy 2.2.1, edge-tts 7.4.3,
  Pillow 11.3.0, NumPy 2.5.5, faster-whisper 1.2.1 (verified 2026-12-27).
  Missing here: ImageMagick, Inkscape, Kokoro/Piper, KFGQPC font.
