---
name: quran-mockup-video-production
description: Quran Media Corner mockup/carousel/story/video production with documented tool APIs — Python 3.12+Pillow (raqm RTL Arabic, pathlib/subprocess/json/venv/typing), Node.js v24 (CLI, fs/path/child_process, ESM/CJS, npm/npx), FFmpeg loudnorm/subtitles, Remotion+Tailwind, HyperFrames HTML/CSS/GSAP, fonts/licences, quran.ai grounding. Use before any next-course mockup, carousel, story, thumbnail or lesson/recitation video. 4K sizes, dark card never white, equal square grid background, safe margins, -14 LUFS, SRT, frame-check, provenance labelling.
---

# Quran Mockup & Video Production — documented-tools skill

Boss order 2026-12-27: read all documentation first, update skills, then mockup.
Companions: `quran-remotion-tailwind-design` (course style map, icon licences),
`~/workspace/videos/quran-media-corner/BRAND-GUIDE.md` (language part skipped),
`arabic-alphabet-course-style-guide.md` (Variant A, alphabet course only).

## 0. Locked output rules (Boss)

- **Generated/designed at exact size, never cropped video frames** (crops cut top/bottom).
- **4K:** carousel **2160×2700**, story **2160×3840**, vertical video **2160×3840**,
  horizontal video **3840×2160**. (1080-wide only for social upload copies, e.g. 720×1280 reels.)
- **Card dark emerald/charcoal, never white/ivory card.** Ivory/gold text on dark.
- **Equal square grid in background** behind card: cell must divide BOTH dimensions
  exactly (2160×2700 → 180px = 12×15; 2160×3840 → 180px = 12×21.33 ✗ use 192px
  = 11.25 ✗; use 240px = 9×16 ✓ or 160px = 13.5 ✗ — always compute gcd-friendly cell:
  2160×3840 gcd 480 → cell 240/160? 3840/160=24, 2160/160=13.5 ✗, so 240 or 120).
  Subtle gold/emerald lines, low alpha, stronger every 3rd line.
- Safe margins ≥72px at 2160 wide (≥140px top/bottom on vertical video for Shorts UI);
  nothing cut at edges; gold heading bigger + space above; round logo, gold ring.
- Palette: emerald #064E3B, deep #032D23/#022c22, gold #D4AF37, light gold #F0D98A,
  ivory #F8F5EC, charcoal #202522. Course style inherits its row in the 33-course map.
- Audio **-14 LUFS**, TP -1.5, no music under recitation, own/CC0/licensed only.
- Timed English **SRT** uploaded in Studio; on-screen caption single line only.
- **Provenance label every delivery:** source of Arabic/translation (quran.ai edition),
  audio source, renderer used, sample vs lesson vs reference. Never present placeholder
  Arabic as Quranic text.

## 1. Local versions (verified 2026-12-27)

| Tool | Version |
|---|---|
| Python | 3.12.3 |
| Pillow | 10.2.0, libraqm 0.10.1 ✓, FreeType 2.13.2 |
| FFmpeg/ffprobe | 9.1 (`loudnorm`, `ebur128`, `subtitles`, `ass`, `drawtext` all present) |
| Node | v24.22.1 (npm/npx 10.9.4, V8 13.6, modules 137) |
| pip | 24.0 (python3.12, system dist-packages) |
| Remotion | 4.0.290 in `~/workspace/videos/quran-media-corner/remotion-kit/` |
| HyperFrames | 0.10.75 via `npx hyperframes` (not globally installed) |

Re-verify before relying: `python3 -c "from PIL import features; print(features.check('raqm'))"`,
`ffmpeg -version`, `npx hyperframes doctor`.

## 2. Pillow — documented API (pillow.readthedocs.io ImageDraw/ImageFont)

- `ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)` — Raqm is
  default when libraqm installed; **recommended for all non-English text**.
  Without raqm, BASIC layout = LTR only, Arabic letters disconnected/reversed = broken.
- `draw.text(xy, text, font=, fill=, anchor="ma", direction="rtl", language="ar")` —
  `direction` ("rtl"/"ltr"/"ttb"), `features` (OpenType, e.g. "-liga"), `language`
  (BCP 47) all **require libraqm**. Never pre-reverse Arabic strings or use
  arabic_reshaper/python-bidi with raqm — double-shaping breaks joining.
- Measure before drawing: `draw.textbbox(xy, text, font, anchor, direction, language)`
  (no `fill` kwarg — verified TypeError 2026-12-27),
  `draw.textlength(...)`. Assert bbox inside safe margins; shrink/split, never overflow.
- Newlines: `text()` forwards to `multiline_text()`; Raqm `getmask/getlength` raise on
  newlines — draw line by line for Arabic.
- Partial opacity: draw on RGBA overlay, `Image.alpha_composite`. Grid: RGBA layer
  lines then composite behind card.
- `draw.rounded_rectangle(xy, radius, fill, outline, width)` radius ≤ half min side.
- Save JPEG quality 92+ for carousels; PNG for thumbnails with text.

## 3. Fonts & licences

| Font | Local path | Licence | Use |
|---|---|---|---|
| Noto Naskh Arabic Bold | /usr/share/fonts/truetype/noto/ | SIL OFL 1.1 | Arabic letters/lessons |
| Scheherazade New Bold | ~/.fonts/ | SIL OFL 1.1 (reserved names Scheherazade/SIL) | fully vocalised Quran text |
| Jameel Noori Nastaleeq | ~/.fonts/ | verify per-file before redistribution | Urdu |
| Montserrat Black / Poppins | ~/.fonts/ | OFL 1.1 | headings / dot notes |
| DejaVu Sans | /usr/share/fonts/truetype/dejavu/ | permissive (Bitstream Vera) | fallback only, not brand |
| KFGQPC Uthmanic HAFS | not installed locally | KFGQPC: free use/copy/distribute, not sell/modify | only from official source, record provenance |

OFL: commercial use/embed OK, keep licence with redistributed font files, modified
versions must not use Reserved Font Names. Amiri Quran (brand guide) not installed —
use Scheherazade New/Noto Naskh and label the substitution.

## 4. FFmpeg — documented filters (ffmpeg.org/ffmpeg-filters.html, `ffmpeg -h filter=`)

- Loudness two-pass (single pass is approximate/dynamic):
  ```bash
  ffmpeg -i in.mp4 -map 0:a -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null -
  ffmpeg -i in.mp4 -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=..:measured_TP=..:measured_LRA=..:measured_thresh=..:offset=..:linear=true,aresample=48000" -c:v copy -c:a aac -b:a 192k out.mp4
  ```
  loudnorm resamples to 192kHz internally — always `aresample=48000` after.
  Measure-only: `ffmpeg -i in.mp4 -af ebur128=peak=true -f null -`.
- Subtitles burn (only when ordered; default is Studio SRT): `-vf "subtitles=caps.srt:force_style='FontName=...,FontSize=..'"` (libass); ASS via `ass=` filter.
  Escape `:`/`'` in paths. SRT cues: `HH:MM:SS,mmm --> HH:MM:SS,mmm`, blank line between.
- Encode master: `-c:v libx264 -pix_fmt yuv420p -crf 16-18 -preset medium -c:a aac -movflags +faststart`.
- Contact sheet: `-vf "fps=1,scale=270:480,tile=6x8"`. Probe: `ffprobe -show_entries stream=width,height,codec_name -show_entries format=duration`.
- Silence timing for recitation alignment: `-af silencedetect=noise=-35dB:d=0.3`.

## 5. Remotion + Tailwind (remotion.dev/docs)

- Composition = React component + width/height/fps/durationInFrames, registered via
  `registerRoot` + `<Composition id component durationInFrames fps width height/>`.
  4K vertical: width 2160 height 3840; horizontal 3840×2160.
- `<AbsoluteFill>` full-frame layers (later children on top); `<Sequence from durationInFrames>`
  time-shifts children (their `useCurrentFrame()` resets to 0); `interpolate`/`spring` motion.
  Deterministic only — no Math.random/Date.now (parallel frame render flicker).
- Render: `npx remotion render src/index.ts <CompositionId> out/<name>.mp4 --concurrency=1`
  (flags: --props JSON, --codec h264, --crf, --frames, --width/--height/--fps overrides).
  Still: `npx remotion still <id> out/thumb.png --frame=0`.
- Tailwind v4 via Vite (`@tailwindcss/vite`, `@remotion/tailwind-v4`), `@theme` brand tokens.
- Sandbox port error "No available ports found" → patch port check / `--port`.

## 6. HyperFrames (hyperframes.heygen.com/introduction; CLI 0.10.75 verified)

HTML/CSS/JS → video; agent writes editable project; renderer asks for each exact
frame (no dropped moments). Requires Node 22+ (local v24 ✓), FFmpeg ✓, headless
Chrome (Puppeteer bundled Chromium). **Local doctor blockers 2026-12-27:** Chrome
refused — `~/.cache` group-writable (fix: `chmod go-w ~/.cache` by owner, or set
`HYPERFRAMES_CACHE_DIR` to a private dir); low RAM (0.4GB free) and /tmp cache space
(`HYPERFRAMES_EXTRACT_CACHE_DIR` / `--frames-cache-dir`). Do not render until fixed;
never change cache permissions unasked.

- Scaffold: `npx hyperframes init <name> --resolution portrait-4k|landscape-4k --tailwind`
  (presets: portrait-4k 2160×3840, landscape-4k 3840×2160, portrait 1080×1920…).
- Composition: root `<div data-composition-id="root" data-width="2160" data-height="3840">`;
  nested via `data-composition-src`; variables via `data-composition-variables`
  (declaration array on <html>) + `data-variable-values` (per-instance object) +
  CLI `--variables '{...}'`; read with `window.__hyperframes.getVariables()`.
- Timing `data-*`: `data-start`, `data-duration` (seconds), `data-media-start` (trim),
  `data-volume` (1=0dB, max 3.98), `data-fade-in/out`, `data-has-audio="true"`,
  `data-track-index` display-only (paint order = CSS z-index). Timed elements get `class="clip"`.
- **Audio id rule:** every `<audio>`/`<video>` clip needs a unique `id` and explicit
  `data-start`/`data-duration`; silent footage `muted`, footage with sound `data-has-audio`.
  Verify with `hyperframes lint`/`check` before render — missing ids/timing = silent render.
- GSAP: paused timelines only, registered `window.__timelines["<composition-id>"] = tl`;
  position arg = absolute seconds; supported set/to/from/fromTo; props opacity/x/y/scale/rotation.
  CDN script tag in composition (offline render needs vendored copy — check before 4K render).
- Gate: `npx hyperframes lint` → `npx hyperframes check` (lint+runtime+layout+contrast)
  → `preview` (studio, port 3002) → `render`.
- Render: `npx hyperframes render -o out.mp4 -f 30 -q delivery` (quality draft/looks
  [default, CRF16]/delivery/standard/high; fps 1-240 or rational; --format mp4/webm/mov/
  gif/png-sequence/hls; --crf xor --video-bitrate; --workers auto, ~256MB RAM each —
  cap workers on this VM; --docker deterministic fonts/Chrome when Docker available).
- Quran use: same locked rules — dark card, grid background (CSS repeating-linear-gradient
  equal cells), dir="rtl" lang="ar" Arabic with @font-face local OFL fonts, quran.ai text only,
  -14 LUFS post-pass with FFmpeg loudnorm, SRT sidecar for Studio.

## 6b. Tailwind CSS v4 (tailwindcss.com/docs; local 4.3.5 in remotion-kit)

- CSS-first config: `@import "tailwindcss";` + `@theme { --color-gold:#D4AF37; --font-display:... }`
  tokens become utilities (`bg-gold`, `font-display`). No tailwind.config.js in v4.
  Build: Vite plugin `@tailwindcss/vite` (Remotion kit) or PostCSS `@tailwindcss/postcss`;
  HyperFrames: `init --tailwind` browser-runtime (vendored/offline check before render).
- Utilities: spacing scale derives from `--spacing` 0.25rem (p-4=1rem); at 4K canvas
  root font-size is still 16px unless set — **scale explicitly**: design at 1080 wide
  then `transform: scale(2)` on a 2160 canvas, or use arbitrary px values
  (`text-[240px]`, `p-[144px]`, `rounded-[72px]`, `w-[2160px] h-[3840px]`).
  Arbitrary values: square brackets, spaces→underscores, CSS vars without var() wrapper.
- Responsive variants (sm/md/lg) respond to viewport, NOT composition size — in
  Remotion/HyperFrames fixed canvas they are misleading; use container queries
  (`@container`, `@md:`) or fixed arbitrary sizes per format instead.
- RTL: set `dir="rtl" lang="ar"` on Arabic blocks; use logical utilities
  `ms-/me-/ps-/pe-/start-/end-/text-start/border-s/border-e` (inline-start/end flip
  with direction); `rtl:`/`ltr:` variants for exceptions. Never physical ml/mr on Arabic rows.
- Dark mode: `dark:` variant = prefers-color-scheme by default; QMC is always dark —
  hard-code dark palette, do not rely on dark: (headless Chrome scheme varies).
  `scheme-dark` sets color-scheme.
- `@apply` inlines utilities into custom CSS (component classes like `.qmc-card`);
  `@utility` custom utilities, `@variant`/`@custom-variant`, `@reference` for
  @apply inside component style blocks. Prefer utilities in markup; @apply sparingly.
- Grid background: arbitrary `bg-[linear-gradient(...),linear-gradient(...)]` +
  `bg-[size:180px_180px]` equal cells, or inline SVG pattern; verify cell divides canvas.

## 6c. Node.js v24 (nodejs.org/docs/api; local v24.22.1, npm/npx 10.9.4)

Runtime under HyperFrames/Remotion/Tailwind. Verify: `node --version`,
`npm --version`, `node -p process.versions`, `node --help` / `man node`.

- **CLI:** `node [options] [script] [--] [args]`; entry point resolved relative to
  cwd; `-e "script"` eval, `-` stdin, `-c/--check` syntax-check without running,
  `--` ends node options (script args after). CLI options beat `NODE_OPTIONS` env.
  Useful: `--max-old-space-size=<MB>` (4K render heap), `--env-file=.env`,
  `--watch` (dev only, never render), `--trace-warnings`.
  Permission model (`--permission` + `--allow-fs-read/write`, `--allow-child-process`,
  `--allow-worker`) is opt-in — renderers need fs+child_process+workers, do not
  enable it for HyperFrames/Remotion renders.
- **ESM vs CJS:** nearest `package.json` `"type":"module"` ⇒ `.js` = ESM;
  `.mjs` always ESM, `.cjs` always CJS, no type field ⇒ CJS. ESM: `import/export`,
  top-level await, relative specifiers need extension (`./util.js`),
  no `__dirname/__filename` — use `import.meta.dirname`/`import.meta.filename`
  (Node 20.11+) or `fileURLToPath(import.meta.url)`. CJS: `require/module.exports`,
  synchronous. ESM imports CJS (module.exports = default; named only if statically
  detectable); CJS `require()` of ESM works v22.12+ only without top-level await,
  else `await import()`. Built-ins with `node:` prefix (`node:fs/promises`) —
  cannot be shadowed by a package. Check remotion-kit `package.json` type/scripts
  before adding files (scripts: render/dev/build/preview; no `"type"` ⇒ CJS default,
  TS entry handled by Remotion/Vite bundling).
- **fs/path:** prefer `node:fs/promises` (`readFile/writeFile/mkdir({recursive:true})/
  readdir/stat/rm/copyFile`) async; `*Sync` only in small CLI scripts, never in
  render loops. Always `encoding:"utf8"` for text/JSON/SRT; no encoding ⇒ Buffer.
  Paths via `node:path` `join/resolve/dirname/basename/extname/relative` — never
  string-concatenate. `path.resolve` is cwd-based; anchor outputs to
  `import.meta.dirname`, not cwd, so renders work from any directory.
  JSON: `JSON.parse(await readFile(p,"utf8"))`, write `JSON.stringify(obj,null,2)+"\n"`.
  Large video files: streams `createReadStream` + `pipeline` from
  `node:stream/promises`, never readFile a master into memory.
- **child_process:** `spawn(cmd,args,{cwd,env,stdio})` streaming (FFmpeg/Chrome
  renders, long output); `execFile(cmd,args)` buffered, no shell — default choice
  for ffprobe/ffmpeg one-shots, promisify via `node:util`. `exec` runs a shell —
  avoid; never interpolate untrusted/Arabic filenames into shell strings, pass
  args arrays. Always handle `error` + `close` (exit code/signal), cap concurrency
  on this VM (RAM), set `env` explicitly (inherit + overrides, e.g.
  HYPERFRAMES_CACHE_DIR), kill child tree on timeout.
- **npm/npx:** `npm ci` reproducible install from package-lock (preferred over
  `npm install` in existing kit — install mutates lockfile); `npm run <script> -- <args>`
  passes args through; `npx <pkg>` runs local `node_modules/.bin` first, else
  downloads to cache (HyperFrames 0.10.75 runs this way — pin version
  `npx hyperframes@0.10.75` for reproducibility, record version in delivery).
  Semver `^` in package.json ≠ exact — lockfile is truth. Global installs avoided;
  project-local only. `npm list --depth=0`, `npm outdated` to audit.

## 6d. Python 3.12 (docs.python.org/3.12; local 3.12.3, pip 24.0)

Renderer/orchestrator for Pillow carousels, packs, FFmpeg calls, quran.ai client.

- **pathlib:** `from pathlib import Path`; `Path(__file__).resolve().parent` anchor,
  `/` joins (absolute segment discards previous — check user-supplied segments),
  `.expanduser()`, `.resolve()` (symlinks+`..`), `.parent/.name/.stem/.suffix`,
  `.with_suffix()/.with_name()`, `.mkdir(parents=True, exist_ok=True)`,
  `.glob("**/*.png")`, `.iterdir()`, `.exists()/.is_file()/.stat().st_size`.
  `read_text/write_text(encoding="utf-8")` always explicit encoding (Arabic/Urdu);
  `read_bytes/write_bytes` for media. Path is `os.PathLike` — passes directly to
  PIL `Image.open(path)`/`im.save(path)` and subprocess args (str() if API demands).
  3.12: `Path.walk()`, subclassable Path, `glob(case_sensitive=)`.
- **subprocess:** `subprocess.run([cmd,*args], check=True, capture_output=True,
  text=True, encoding="utf-8", timeout=..., cwd=path)` — list args, `shell=False`
  default, never shell strings with filenames/Arabic. `check=True` raises
  `CalledProcessError` (returncode/stdout/stderr) — catch and report, never
  swallow. Timeout raises `TimeoutExpired` and kills child. Long renders:
  `Popen` + `communicate()` (avoid wait()+PIPE deadlock), stream stderr to log.
  Same rules calling ffmpeg/ffprobe/node/npx from Python as §6c.
- **json:** `json.loads(path.read_text(encoding="utf-8"))`;
  `json.dumps(obj, ensure_ascii=False, indent=2)` for Arabic-readable packs
  (default ensure_ascii=True escapes to \uXXXX — valid but unreadable, and
  double-encoding risk if later treated as text). `allow_nan=False` for strict
  JSON handed to Node/JS (NaN/Infinity tokens break JSON.parse).
  `default=str` for Path/datetime. Validate with `python3 -m json.tool file`.
- **venv/pip:** `python3 -m venv .venv`, run `.venv/bin/python` directly (no
  activation needed in scripts); `python3 -m pip install` (module form pins pip
  to that interpreter). 3.12 venvs do not preinstall setuptools. System python
  here is externally managed (dist-packages) — do not pip-install into it
  unasked; project venv or existing Pillow 10.2.0. Pin versions
  (`Pillow==10.2.0`) in requirements, record in delivery provenance.
- **typing:** annotate render functions (`def slide(title: str, size: tuple[int,int])
  -> Image.Image`), `TypedDict` for lesson/pack JSON records, `Literal` for
  format/mode, `X | None` unions, built-in generics `list[Path]`. 3.12 PEP 695
  `type Size = tuple[int,int]`, `def f[T](...)`. Hints not enforced at runtime —
  still assert dimensions/Arabic at runtime (§8 gate). `from __future__ import
  annotations` for forward refs.
- **PIL integration:** §2 rules; open with context manager
  (`with Image.open(p) as im:`), `.convert("RGB")` before JPEG save (RGBA→JPEG
  errors), verify `im.size` after save by reopening, `features.check("raqm")`
  gate at script start — fail loudly, never render disconnected Arabic.

## 7. quran.ai grounding (custom.quran-ai CONNECTOR.md, quran.ai/docs)

- Client: `python3 ~/workspace/custom-connectors/custom.quran-ai/bin/client.py call-tool --name <tool> --arguments-file args.json`
- Call `fetch_grounding_rules` first; pass `grounding_nonce` after.
- Arabic `fetch_quran` edition `ar-indopak`; translation `fetch_translation`
  `en-abdel-haleem` (locked; Sahih only if Boss rules edition conflict).
  Translation editions via fetch_quran return empty — known pitfall.
- Also: `fetch_tafsir` (en-ibn-kathir), `fetch_word_morphology`, `fetch_quran_metadata`,
  `search_*`, `list_editions`; pagination via opaque `continuation`.
- Never Quran text/translation/tafsir from memory. Strip PUA waqf glyphs U+E021/U+E022
  for display fonts; keep waqf marks attached to words; frame-check character by character.

## 8. Frame-check gate (all must pass before presenting/upload)

Dimensions exact (PIL/ffprobe) · Arabic joined/shaped, dots correct, vs quran.ai ·
no white card · grid equal squares full frame · safe margins, nothing cut ·
round logo · heading hierarchy 1-second readable · contrast ivory/gold on dark ·
single-line caption · SRT cues match audio · -14 LUFS measured · provenance labelled ·
contact sheet inspected at full size, not only thumbnail.

## Docs read 2026-12-27
- https://pillow.readthedocs.io/en/latest/reference/ImageDraw.html
- https://pillow.readthedocs.io/en/latest/reference/ImageFont.html
- https://ffmpeg.org/ffmpeg-filters.html#loudnorm (via search + local `ffmpeg -h filter=loudnorm`)
- https://www.remotion.dev/docs/cli/render , https://www.remotion.dev/docs/dataset-render
- https://hyperframes.heygen.com/introduction + `hyperframes docs data-attributes|compositions|audio|gsap|rendering`, `--help`/`doctor` 0.10.75
- https://tailwindcss.com/docs/functions-and-directives (v4 @theme/@apply/@utility, RTL logical props, arbitrary values)
- Node.js: https://nodejs.org/docs/v22.18.0/api/cli.html (CLI/entry-point/ESM-CJS/
  permission model) + local `node --help`, `node -p process.versions` v24.22.1,
  npm/npx 10.9.4; fs/path/child_process/packages per nodejs.org API docs
- Python 3.12: https://docs.python.org/release/3.12.1/library/pathlib.html ,
  https://docs.python.org/release/3.12.7/library/json.html ,
  https://docs.python.org/release/3.12.8/library/index.html + local
  `help(subprocess.run)`, python3 3.12.3 / pip 24.0; venv/typing per docs.python.org/3.12
- Local: quran-remotion-tailwind-design SKILL.md, BRAND-GUIDE.md,
  arabic-alphabet-course-style-guide.md, custom.quran-ai CONNECTOR.md

## HyperFrames local fix (2026-12-27, Boss order)
- `chmod go-w ~/.cache ~/workspace ~` fixed Chrome refusal. Doctor: Chrome ✓ (downloads chrome-headless-shell on first render), Fonts ✓.
- Always set `HYPERFRAMES_CACHE_DIR=$HOME/workspace/.hyperframes-cache HYPERFRAMES_EXTRACT_CACHE_DIR=$HOME/workspace/.hyperframes-frames` (frames cache off /tmp, 65GB free).
- Remaining doctor warning: RAM 7.8GB total, ~0.5GB available — render short/low-concurrency, expect possible OOM on long 4K; Docker/TTS/BGM optional, not installed.
