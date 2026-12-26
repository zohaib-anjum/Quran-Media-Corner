# Reference Visuals — style frames & visual spec

Reference visuals are style frames we design and approve BEFORE building a
course (design-first). One approved style frame per course/scene type;
lessons inherit it, never improvise per lesson.

## Canvas sizes (exact, generated — never cropped frames)

| Deliverable | Size | Grid cell (divides both) |
|---|---|---|
| Vertical video / Short | 2160×3840 | 240px (9×16) or 120px |
| Horizontal video | 3840×2160 | 240px (16×9) or 120px |
| Carousel slide | 2160×2700 | 180px (12×15) |
| Story | 2160×3840 | 240px (9×16) |
| Thumbnail | 3840×2160 master, export 1280×720 | 240px |

Social upload copies may be downscaled (e.g. 720×1280) from the 4K master —
downscale only, never crop, never upscale a small render.

## Brand

- Emerald `#064E3B`, deep `#032D23`, gold `#D4AF37`, light gold `#F0D98A`,
  ivory `#F8F5EC`, charcoal `#202522`, card `#0A1A17` (dark emerald/charcoal).
- **Card never white/ivory.** Ivory/gold text on dark only.
- Equal square grid in background, subtle gold lines (alpha ~0.10), stronger
  every 3rd line, behind the card.
- Round logo with gold ring, clean/transparent, top centre or top corner
  per course style frame; never stretched, never on white box.
- High contrast: ivory on card ≥ 10:1; gold headings on emerald checked in
  `hyperframes check` contrast audit.

## Safe margins

- 2160-wide: ≥140px sides, ≥200px top, ≥260px bottom (Shorts UI: title,
  buttons, caption zone). 3840-wide horizontal: ≥180px all sides.
- Nothing cut at edges: measure Arabic bbox before drawing (Pillow
  `textbbox` / browser layout), shrink or split lines, never overflow.
- Hero Arabic centred, one ayah/letter group per card; heading above hero
  with clear space; transliteration + meaning below in smaller sizes.

## Typography

| Role | Font | Notes |
|---|---|---|
| Arabic hero (lessons) | Noto Naskh Arabic Bold | OFL; RTL shaping via libraqm/browser |
| Vocalised Quran text | Scheherazade New / KFGQPC Uthmanic HAFS | provenance recorded; never substitute silently |
| Urdu | Jameel Noori Nastaleeq | verify licence per file |
| English heading | Montserrat Black / Poppins Bold | OFL |
| English body/caption | Poppins / Montserrat | single-line captions |

Type scale at 2160 wide: heading 110–140px, Arabic hero 150–260px
(letters larger), transliteration 58–72px, meaning 54–64px, caption 56px,
footer/CTA 52–58px. Line-height Arabic ≥1.5 (diacritics), English 1.15–1.3.

Arabic rules: `direction: rtl; lang="ar"`; never letter-space Arabic, never
split Arabic words into letters for animation, never pre-reverse strings.
Quran text/translation only from quran.ai locked editions
(`ar-indopak` / `en-abdel-haleem`); placeholder Arabic in templates is
labelled placeholder and must be replaced before render.

## Style-frame checklist (approve before lessons)

- [ ] Cover frame, content frame, quiz/CTA frame at exact 4K size
- [ ] Dark card, grid, safe margins, logo placement verified visually
- [ ] Arabic shaping/dots/diacritics frame-checked at 100% zoom
- [ ] Heading/hero/meaning hierarchy readable on a phone thumbnail
- [ ] Motion notes attached (see MOTION-SYSTEM.md timings)
- [ ] Labelled: reference / sample / pilot / lesson — never mixed

## Reference assets

`assets/reference/` holds our own approved style frames and licensed
reference only (see its README). No copyrighted screenshots, no scraped
frames from other channels, no video masters in git.
