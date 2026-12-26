# Sample specs
Composition: compositions/sample-lesson10-highend.html (1080x1920, 26.3s, 6 scenes)
Thumbnail 2160x3840, carousel 2160x2700, dark emerald/gold, 120px grid @1080 (240 @4K), dark card #0a1a17 never white, round logo, safe margins.
sample.mp4 delivered in chat/Drive — no video master binary in git.
Render: TMPDIR + HYPERFRAMES_CACHE_DIR/EXTRACT_CACHE_DIR env, npx hyperframes@0.10.75 render -q standard -f 30, then FFmpeg loudnorm two-pass -14 LUFS AAC192 48kHz.
