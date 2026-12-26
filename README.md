# Quran HyperFrames

Private production repo for Quran Media Corner lesson/recitation videos built with
[HyperFrames](https://hyperframes.heygen.com/introduction) (HTML/CSS/GSAP compositions,
frame-by-frame headless-Chrome capture, FFmpeg encode) + Tailwind CSS.

## Locked output rules

- Generated/designed at exact size, never cropped video frames.
- 4K: carousel 2160×2700, story 2160×3840, vertical video 2160×3840,
  horizontal video 3840×2160.
- Card dark emerald/charcoal, never white. Ivory/gold text on dark.
- Equal square grid in background (cell divides both dimensions exactly).
- Safe margins, nothing cut at edges.
- Audio -14 LUFS, no music under recitation, own/CC0/licensed only.
- Quran text/translation only from verified source (quran.ai, locked editions
  `ar-indopak` / `en-abdel-haleem`); label provenance on every delivery.

Palette: emerald `#064E3B`, deep `#032D23`, gold `#D4AF37`, light gold `#F0D98A`,
ivory `#F8F5EC`, charcoal `#202522`.

## Toolchain (pinned)

| Tool | Version |
|---|---|
| Node.js | v24 (22+ required) |
| HyperFrames | 0.10.75 (pinned in package.json scripts) |
| Tailwind CSS | 4.x (browser runtime in compositions) |
| GSAP | 3.15.0 (CDN in compositions) |
| FFmpeg | 9.1 local |
| Python + Pillow | 3.12 / 10.2 (carousels, frame checks) |

Docs: [MOTION-SYSTEM](docs/MOTION-SYSTEM.md) · [REFERENCE-VISUALS](docs/REFERENCE-VISUALS.md) ·
[PIPELINE](docs/PIPELINE.md) · [TOOLS](docs/TOOLS.md) · [PRODUCTION-SKILL](docs/PRODUCTION-SKILL.md)

## Setup

```bash
npm install
export HYPERFRAMES_CACHE_DIR="$HOME/workspace/.hyperframes-cache"
export HYPERFRAMES_EXTRACT_CACHE_DIR="$HOME/workspace/.hyperframes-frames"
npx hyperframes@0.10.75 doctor
```

Local fix (2026-12-27): if doctor refuses Chrome because `~/.cache` is
group-writable, run `chmod go-w ~/.cache` (and parents) or point
`HYPERFRAMES_CACHE_DIR` at a private directory. Keep the frames cache off
`/tmp` for long 4K renders. Low RAM warning: render short / low concurrency.

## Workflow

```bash
npm run check     # lint + browser audit (runtime, overflow, contrast)
npm run dev       # live preview
npm run render    # render index.html to MP4
# specific composition:
npx hyperframes@0.10.75 render --composition compositions/lesson10-similar-letters.html --output out.mp4
```

Gate every render: lint → check → preview → render. Every `<audio>`/`<video>`
clip needs a unique `id` plus explicit `data-start`/`data-duration`, or the
mixer ignores it. GSAP timelines: `{ paused: true }`, registered on
`window.__timelines[composition-id]`.

## Layout

- `index.html` — main composition (portrait-4k scaffold)
- `compositions/` — Lesson 10 + templates: recitation, lesson, quiz/CTA,
  horizontal, carousel, story (motion placeholders, lint clean)
- `assets/reference/` — approved style frames structure (no copyrighted assets)
- `scripts/` — check, render, loudnorm (-14 LUFS), frame-check helpers
- `docs/` — motion system, reference visuals, pipeline, tools, production skill

No secrets, contact details, or video masters in this repo.
