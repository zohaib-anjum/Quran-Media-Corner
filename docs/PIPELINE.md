# Pipeline — quran.ai text to published video

```
quran.ai (verified text) → script/cue sheet → HyperFrames or Remotion
→ FFmpeg loudnorm -14 LUFS → SRT → thumbnail/carousel/story
→ duplicate check → upload → pin + Community/social with YT link
```

## 1. Text & script (source of truth)

- Quran text, translation, tafsir, morphology ONLY from connected quran.ai;
  locked editions Arabic `ar-indopak`, translation `en-abdel-haleem`.
  Save raw JSON + pack.md with provenance; label anything not from quran.ai.
- Script: hook → teach/recite → practice → quiz/CTA. Cue sheet with
  start/end per ayah/letter/word drives captions + word highlight.
- Never invent ayah, translation, Hadith or fiqh. Unknown = verify first.

## 2. Composition (HyperFrames default, Remotion alternative)

- HyperFrames: HTML/CSS/GSAP + Tailwind, templates in `compositions/`.
  Gate: `lint → check → preview → render -q delivery -f 30`.
- Remotion: React compositions where component reuse wins; same sizes,
  palette, motion timings. One renderer per video, labelled in delivery.
- Design-first: approved style frame (REFERENCE-VISUALS.md) before lessons;
  each course keeps its own style inside the locked structure.
- Audio: own recorded / CC0 / licensed only; unique `id` + timing per clip;
  no music under recitation; never silent.

## 3. Audio finish (FFmpeg)

- Two-pass `loudnorm` to **-14 LUFS**, TP -1.5, LRA 11; `aresample=48000`
  after (loudnorm runs 192kHz internally). Script: `scripts/loudnorm.sh`.
- Proof-listen final mix; state audio source in every delivery.

## 4. Subtitles

- Timed English SRT from cue sheet (real .srt file, not a renamed doc);
  upload in Studio after publish, verify Published. On-screen caption
  single line, word-by-word highlight synced to same cues.

## 5. Thumbnail / carousel / story

- Generated at exact 4K size (REFERENCE-VISUALS.md), dark card, grid,
  safe margins — never cropped video frames.
- Carousel 2160×2700 (cover → per-letter/ayah → quiz/CTA with YT link),
  story 2160×3840. Frame-check Arabic on contact sheet before posting.

## 6. Upload checklist

- [ ] Duplicate check: same lesson/surah in any version exists → skip, report URL
- [ ] Identity: exact channel/Page/account verified before upload/post
- [ ] Recitation: Unlisted hold + Studio Checks zero claims before Public
      (own-recorded audio: no claim hold needed when Boss confirms)
- [ ] Title/description/tags from pack; contact block in description
- [ ] Custom thumbnail, playlist (Shorts vs horizontal pair per course),
      Education, not-for-kids, language, AI disclosure No unless required
- [ ] SRT Published; pinned engagement comment after Public
- [ ] Community post (image/carousel + quiz/poll rotation) + FB/IG carousel
      + story + TikTok photo, every post carries related YouTube link
- [ ] Dashboard checkmarks only for verified-live destinations
- [ ] Report live links per platform; blocked platform = exact one switch
      needed, backfill owed, never skipped silently
