# Sample high-end video — Lesson 10 Similar Looking Letters (SAMPLE, not posted)

- sample.mp4: 1080x1920 (labelled — RAM ~0.5GB free, 4K render not attempted), 26.3s, 30fps H.264, AAC 48kHz stereo 192kbps, loudnorm two-pass verified -13.99 LUFS / TP -2.40
- thumbnail.jpg 2160x3840, carousel-slide.jpg 2160x2700 (Pillow, dark card, grid, round logo)
- subtitles.srt: faster-whisper tiny word timestamps, text corrected for letter names
- contact.jpg frame-checked: Arabic RTL correct, dots correct, dark card no white, grid background, nothing cut

## Tools actually used
quran.ai pack (ar-indopak/en-abdel-haleem locked; edition conflict quran-uthmani/en.sahih/en.muyassar pending Boss ruling — not switched), HyperFrames 0.10.75 HTML composition, Tailwind browser runtime, GSAP paused timeline (RTL reveals, kinetic captions, scene transitions), Lucide-style inline SVG icon (book-open, never over Arabic), Piper TTS en_US-lessac-medium (TTS narration, labelled), FFmpeg/ffprobe loudnorm, faster-whisper, Pillow, Python, Node/npx, HTML/CSS/JS, JSON/SRT.

## Not used / blocked (honest)
edge-tts BLOCKED (proxy SSL to speech.platform.bing.com) — Piper fallback used. Remotion, Video Shotcraft, Motion Canvas, Kokoro, ImageMagick, Inkscape, Canva, vidIQ, MoviePy, pydub, NumPy (only whisper input), KFGQPC font (not installed, system Arabic font used), TypeScript/React not in this composition. 4K video not rendered (RAM).
