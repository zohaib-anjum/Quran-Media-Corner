# Setup breakdown — Quran Media Corner production pipeline

Applied 2026-12-27 at Boss order ("Apply it - update skill + GitHub").
Source: breakdown pasted by Boss. This file records it as the target setup;
local install status is in the table at the end — do not claim a tool is
installed here unless that table says verified.

## ⚠️ Edition conflict — Boss ruling pending, locked editions NOT switched

| | Breakdown (pasted) | Locked in skill/memory |
|---|---|---|
| Arabic script | `quran-uthmani` | `ar-indopak` |
| English translation | `en.sahih` (+ Urdu) | `en-abdel-haleem` |
| Tafsir | `en.muyassar` | `en-ibn-kathir` (used in packs) |

Both sets are recorded. **Production keeps the locked set
(`ar-indopak` / `en-abdel-haleem`) until Boss explicitly rules otherwise.**
Never silently switch editions in a pack, video, carousel or description.
Flag the edition used in every delivery's provenance line.

## 1. Core tools & platforms

- **Data & verification:** quran.ai MCP (https://mcp.qurani.ai/mcp) — Quran
  script, translations, tafsir, morphology, tajweed rules, word audio
  (`ar.wordbyword.hafs`), word images. Quran text/translation/tafsir only
  from quran.ai, never from memory; grounding rules + nonce first.
- **Motion & video engines:** Remotion, Video Shotcraft (transitions),
  HyperFrames (RTL/Nastaleeq framing pre-checks), Motion Skills (calm
  pacing), Motion Canvas.
- **Audio & subtitles:** FFmpeg/ffprobe — **-14 LUFS, 48 kHz stereo AAC
  192 kbps**, two-pass loudnorm + stream mapping; Whisper word-level
  timestamps → UTF-8 `.srt`; edge-tts / Kokoro-82M / Piper neural TTS
  (locked narrator **Charon for C03**). **auto-editor is skipped on
  recitations** — never cut/trim recitation audio with it.
- **Graphics & assets:** ImageMagick, Inkscape, Lucide Icons (2,181 SVGs,
  one library per frame, never over Quranic text), Canva, Google Drive
  for 4K master delivery.
- **SEO & research:** vidIQ keyword clustering / opportunity scoring.
- **Excluded pipelines (do not use):** OpenMontage, MotionClone, OpenMotion.

## 2. Languages

TypeScript/TSX (Remotion compositions, scene timing, component logic) ·
JavaScript (helpers, web automation) · Python (media orchestration,
asyncio subprocesses, Whisper pipelines, `gk.py` utilities) · HTML5
(layout scaffolding, blueprint docs, static previews) · CSS3 (`@font-face`,
custom properties, RTL, Jameel Noori Nastaleeq line-height 1.6–1.9) ·
SVG (Islamic geometric watermarks, golden timeline glow rings 0%→100%,
icon overlays) · JSON (lesson data packs, token configs, Remotion props) ·
SRT UTF-8 (YouTube Studio subtitle cues).

## 3. Libraries & frameworks

React + Tailwind CSS (per-course design systems: Emerald + Amber Variant A
for C03, Obsidian Slate & Bronze for C11) · Pillow/PIL (thumbnails, raster
overlays) · pydub (audio inspection/slicing, 50 ms RMS dip ayah-boundary
alignment) · MoviePy (programmatic clip assembly) · NumPy (waveform/RMS) ·
lucide-react (iconography, never over Quranic text).

## 4. Typography

- Arabic (Quranic): **KFGQPC Uthmanic Script HAFS** (`qpc-hafs.ttf`,
  weight 400, RTL). Not installed locally yet — label any substitute
  (Scheherazade New / Noto Naskh) in provenance.
- Urdu: **Jameel Noori Nastaleeq** (`Jameel Noori Nastaleeq.ttf`,
  line-height 1.6–1.9). Installed locally (`~/.fonts/`).

## 5. Checklists in this repo

- `requirements.txt` — Python deps (venv, never system Python).
- `package.json` — Node deps checklist + `quranSetupChecklist` field.
- `scripts/check-setup.sh` — Linux/macOS setup check.
- `scripts/check-setup.ps1` — Windows PowerShell check (Boss `C:\VideoAI`).

## 6. Local install status (verified 2026-12-27, this machine)

| Item | Status |
|---|---|
| quran.ai MCP | ✅ connected (`~/workspace/custom-connectors/custom.quran-ai/`) |
| HyperFrames 0.10.75 / Tailwind 4 / Node v24 / Remotion 4.0.290 | ✅ |
| FFmpeg/ffprobe 9.1 | ✅ |
| Python 3.12 venv `.venv` (607 MB): pydub 0.25.1, moviepy 2.2.1, edge-tts 7.4.3, Pillow 11.3.0, NumPy 2.5.5, faster-whisper 1.2.1 | ✅ installed 2026-12-27 |
| Whisper | ⚠️ faster-whisper (CTranslate2) installed instead of openai-whisper — same word-timestamp/SRT job, no multi-GB torch install on 7.8 GB RAM box |
| Kokoro-82M / Piper | ❌ not installed (edge-tts covers TTS here; install on Boss PC / on demand) |
| ImageMagick / Inkscape | ❌ missing (no sudo apt here; Pillow covers raster, SVG via code) |
| Video Shotcraft / Motion Canvas / Motion Skills | ❌ not verified installed — treat as Boss-PC tools |
| KFGQPC Uthmanic HAFS font | ❌ missing, substitute labelled |
| Jameel Noori Nastaleeq | ✅ `~/.fonts/JameelNooriNastaleeq.ttf` |
| Canva / Drive / vidIQ | ✅ connectors |
| Lucide | ⚠️ via `lucide-react` checklist in package.json, not vendored |
