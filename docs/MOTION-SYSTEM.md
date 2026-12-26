# Motion System — high-end video generation

HTML is the source of truth. Every composition is deterministic: same HTML +
same assets + same seed = same frames. No wall-clock, no `Math.random()`
without a fixed seed, no network fonts at render time unless pinned.

## Timeline contract (HyperFrames + GSAP)

- Root: `data-composition-id`, `data-width`, `data-height`, `data-start="0"`,
  `data-duration="<seconds>"`.
- Every clip: class `clip`, unique `id`, `data-start`, `data-duration`,
  `data-track-index`. Tracks never overlap on the same index.
- GSAP: one paused master timeline per composition, registered before seek:

```js
const tl = gsap.timeline({ paused: true, defaults: { ease: "power3.out" } });
window.__timelines = window.__timelines || {};
window.__timelines["<composition-id>"] = tl;
tl.seek(0);
```

- Seekable only: no `setTimeout`, no CSS animations that GSAP cannot scrub,
  no `requestAnimationFrame` state. Animation = pure function of time.
- Audio/video clips need a unique `id` + explicit timing or the mixer
  ignores them (silent render). Set `data-volume`, `data-fade-in/out` in
  seconds where supported; verify with `hyperframes docs audio`.

## Easing vocabulary

| Intent | Ease | Duration |
|---|---|---|
| Card / hero reveal | `power3.out` | 0.5–0.8s |
| Letter / word pop | `back.out(1.4)` | 0.35–0.5s |
| Dot highlight pulse | `sine.inOut`, yoyo | 0.4s ×2 |
| Scene exit | `power2.in` | 0.3–0.45s |
| Grid / glow drift | `none` (linear) | full scene |
| Counter / progress | `power1.inOut` | content length |

Never bounce Quranic text. Motion serves reading: reveal → hold → highlight →
hold. Minimum hold after Arabic appears: 1.2s before anything moves over it.

## Reveals & choreography

1. Background grid fades in (opacity 0→1, 0.6s), then stays still or drifts
   ≤12px over the scene (parallax layer 0).
2. Card rises 60–90px + fade (parallax layer 1), gold border draws via
   `scaleX` on a rule or clip-path inset.
3. Arabic hero: mask reveal right-to-left (RTL reading direction),
   `clipPath: inset(0 0 0 100%) → inset(0)`, 0.7s `power3.inOut`.
4. Transliteration/meaning lines stagger 0.12s, y 40→0, opacity.
5. Highlight sweep: gold underline `scaleX 0→1`, transform-origin right for
   Arabic, left for English.
6. Exit: content fades/rises together; background never cuts hard.

Stagger groups (letters, ayah words) 0.25–0.4s apart; total intro ≤2.5s.

## Kinetic type

- Word-by-word captions: one `<span class="word">` per word, GSAP stagger
  opacity 0.25→1 + gold colour on the active word, synced to SRT cue times.
  Single line on screen; next line replaces, never stacks.
- Arabic word highlight follows recitation timing (forced alignment or
  manual cue sheet); highlight = gold + slight scale 1.04, no layout shift
  (reserve line height, `transform` only).
- Headings: split by word (never by letter for Arabic — breaks joining).
  English letter-split allowed for titles only.

## Transitions

| Transition | Use | Notes |
|---|---|---|
| Crossfade + rise | default scene change | 0.4s overlap |
| Mask wipe RTL | ayah → ayah | direction follows reading |
| Grid zoom | lesson section change | scale 1→1.06 background only |
| Flash through gold | quiz reveal only | ≤0.25s, never under recitation |
| Shader: liquid wipe / flash-through-white | catalog blocks | `npx hyperframes add <name>`, list: `add --list` |

Shader transitions are catalog blocks installed into `compositions/`; pin the
installed version in git, test with `lint → check` before first render, and
keep a crossfade fallback composition. No shader over Arabic hero text.

## Audio-reactive (optional, narration-safe)

- Analyse offline (FFmpeg `astats`/`ebur128` or waveform peaks to JSON);
  drive glow/grid opacity from the baked envelope in GSAP — never live mic.
- Amplitude mapping capped: glow opacity 0.08–0.22, scale ≤1.02. Recitation
  scenes: reactive layer OFF by default; lesson/quiz only.
- No music under recitation. Nasheed/bed only where licensed and approved,
  ducked ≥18dB under voice.

## Parallax & depth

Layers: grid (0.2×) → card (0.5×) → hero text (1×) → foreground accents
(1.2×, sparingly). Movement budget ≤90px total at 2160 wide. Shadows are
static (baked in CSS), never animated blur over 4K — render cost.

## Performance rules (4K, low RAM)

- Animate `transform`/`opacity` only. No animated `filter: blur` full-frame,
  no huge box-shadows animating, no backdrop-filter.
- Draft renders first: `--quality draft`, check timing; final `-q delivery -f 30`.
- Short scenes, low concurrency; frames cache off `/tmp`
  (`HYPERFRAMES_EXTRACT_CACHE_DIR`).
