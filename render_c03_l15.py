# Course 03 Lesson 15 Kasra (Zer) - True-4K 60fps Hypermotion render.
# Reconstructed 2026-12-28 from Boss-applied pasted script.
# NOTES / CONFLICTS (do not run until Boss rules + assets supplied):
# - Arabic 1:1 below is Uthmani/Hafs form matching qpc-hafs font. quran.ai
#   ar-indopak (locked edition) reads differently; edition ruling pending.
# - English translation below is Sahih-style, not locked en-abdel-haleem.
# - Design: pasted radial emerald/gold had NO equal square grid; grid added
#   here (240px cells) per locked design rule. Colours/layout otherwise kept.
# - Required assets (missing in Drive 2026-12-28): assets/kasra_medallion.jpg,
#   assets/rahmah_medallion.jpg, assets/c03_l15_kasra_narration.wav
import base64
import json
import os
import subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright

W, H, FPS = 2160, 3840, 60
AUDIO = "assets/narration_norm.m4a"
OUT_DIR = Path("output")
OUT_DIR.mkdir(exist_ok=True)

def get_duration(path: str) -> float:
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", path
    ]).decode().strip()
    return float(out)

def b64_file(path: str, mime: str) -> str:
    data = Path(path).read_bytes()
    return f"data:{mime};base64,{base64.b64encode(data).decode()}"

KASRA_IMG = b64_file("assets/kasra_medallion.jpg", "image/jpeg")
RAHMAH_IMG = b64_file("assets/rahmah_medallion.jpg", "image/jpeg")
HAFS_FONT = b64_file("assets/fonts/qpc-hafs.ttf", "font/ttf")
URDU_FONT = (
    b64_file("assets/fonts/jameel-noori-nastaleeq.ttf", "font/ttf")
    if Path("assets/fonts/jameel-noori-nastaleeq.ttf").exists()
    and Path("assets/fonts/jameel-noori-nastaleeq.ttf").stat().st_size > 10000
    else ""
)

DURATION = get_duration(AUDIO)
TOTAL_FRAMES = int(round(DURATION * FPS))

CUES = [
    (0.00, 5.20, ["Welcome", "to", "Course", "3,", "Lesson", "15:", "Kasra,", "also", "called", "Zer."]),
    (5.25, 12.40, ["Look", "right", "below", "the", "letter.", "Kasra", "is", "a", "short", "slanted", "stroke", "underneath."]),
    (12.45, 19.80, ["It", "makes", "a", "short,", "crisp", '"ee"', "sound,", "like", 'the "i"', 'in "sit"', "—", "never", "stretched."]),
    (19.85, 25.00, ["Let's", "practice", "together.", "Repeat", "after", "me."]),
    (25.05, 31.20, ["Ba", "with", "Kasra:", "Bi.", "Ta", "with", "Kasra:", "Ti."]),
    (31.25, 38.50, ["Tha", "with", "Kasra:", "Thi.", "Meem", "with", "Kasra:", "Mi."]),
    (38.55, 46.50, ["Now", "hear", "Kasra", "at", "the", "opening", "of", "the", "Quran,", "in", "Surah", "Al-Fatihah,", "verse", "1:"]),
    (46.55, 54.80, ["Bismillahi", "r-Rahmani", "r-Rahim.", "Notice", "Bismi", "starts", "and", "ends", "with", "Kasra."]),
    (54.85, 62.20, ["Quick", "quiz:", "Where", "is", "Kasra", "placed", "—", "above", "or", "below", "the", "letter?"]),
    (62.25, 68.50, ["Answer:", "Below", "the", "letter,", "giving", "a", "crisp", '"ee"', "sound!"]),
    (68.55, DURATION, ["Subscribe", "to", "Quran", "Media", "Corner", "for", "Lesson", "16:", "Damma."]),
]

HTML = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  @font-face {{
    font-family: 'KFGQPC Uthmanic Script HAFS';
    src: url('{HAFS_FONT}') format('truetype');
    font-weight: 400;
  }}
  {f"@font-face {{ font-family: 'Jameel Noori Nastaleeq'; src: url('{URDU_FONT}') format('truetype'); }}" if URDU_FONT else ""}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: {W}px; height: {H}px; overflow: hidden; position: relative;
    background:
      linear-gradient(rgba(246,200,76,0.07) 2px, transparent 2px),
      linear-gradient(90deg, rgba(246,200,76,0.07) 2px, transparent 2px),
      radial-gradient(circle at 50% 42%, #0C4A35 0%, #05251A 52%, #020E0A 100%);
    background-size: 240px 240px, 240px 240px, 100% 100%;
    color: #F9F6EE; font-family: 'Segoe UI', 'Noto Sans', sans-serif;
  }}
  .frame {{
    position: absolute; inset: 72px; border: 4px solid rgba(246, 200, 76, 0.45);
    border-radius: 64px; pointer-events: none;
  }}
  .top-bar {{
    position: absolute; top: 150px; left: 140px; right: 140px;
    display: flex; justify-content: space-between; align-items: center;
  }}
  .pill {{
    padding: 24px 48px; border-radius: 999px; font-size: 40px; font-weight: 700;
    letter-spacing: 3px; text-transform: uppercase;
    background: rgba(5, 37, 26, 0.85); border: 3px solid rgba(246, 200, 76, 0.65);
    color: #FFE48F;
  }}
  .stage {{
    position: absolute; top: 380px; left: 140px; right: 140px; bottom: 680px;
    display: flex; flex-direction: column; align-items: center; justify-content: center;
    text-align: center;
  }}
  .ring-wrap {{
    position: relative; width: 1120px; height: 1120px;
    display: flex; align-items: center; justify-content: center;
  }}
  .ring-svg {{ position: absolute; inset: 0; width: 100%; height: 100%; transform: rotate(-90deg); }}
  .medallion {{
    width: 860px; height: 860px; border-radius: 50%; object-fit: cover;
    mix-blend-mode: lighten; opacity: 0.92;
  }}
  .arabic {{
    font-family: 'KFGQPC Uthmanic Script HAFS', serif; font-weight: 400;
    direction: rtl; unicode-bidi: isolate; color: #F9F6EE;
  }}
  .urdu {{
    font-family: 'Jameel Noori Nastaleeq', serif; direction: rtl; color: #FFE48F;
  }}
  .title-main {{ font-size: 118px; font-weight: 800; color: #F6C84C; margin-top: 48px; }}
  .subtitle {{ font-size: 64px; color: #F9F6EE; margin-top: 20px; opacity: 0.92; }}
  .tiles {{
    display: grid; grid-template-columns: repeat(2, 460px); gap: 48px; margin-top: 40px;
  }}
  .tile {{
    background: rgba(5, 37, 26, 0.88); border: 4px solid rgba(246, 200, 76, 0.55);
    border-radius: 44px; padding: 52px 32px; transition: none;
  }}
  .tile.active {{
    background: #F6C84C; border-color: #FFE48F; color: #05251A;
    box-shadow: 0 0 60px rgba(246, 200, 76, 0.55);
  }}
  .tile.active .arabic, .tile.active .tile-lbl {{ color: #05251A; }}
  .tile .arabic {{ font-size: 200px; line-height: 1.25; }}
  .tile-lbl {{ font-size: 56px; font-weight: 700; color: #FFE48F; margin-top: 12px; }}
  .ayah-box {{
    position: relative; width: 1760px; padding: 90px 80px; border-radius: 56px;
    background: rgba(5, 37, 26, 0.82); border: 4px solid rgba(246, 200, 76, 0.6);
    overflow: hidden;
  }}
  .ayah-bg {{
    position: absolute; top: 50%; left: 50%; width: 1100px; height: 1100px;
    transform: translate(-50%, -50%); opacity: 0.22; border-radius: 50%;
    mix-blend-mode: screen; pointer-events: none;
  }}
  .ayah-ar {{ position: relative; font-size: 136px; line-height: 1.85; color: #F9F6EE; }}
  .ayah-en {{ position: relative; font-size: 54px; line-height: 1.45; color: #FFE48F; margin-top: 40px; }}
  .ayah-ref {{ position: relative; font-size: 42px; letter-spacing: 3px; color: #F6C84C; margin-top: 28px; text-transform: uppercase; }}
  .caption-bar {{
    position: absolute; left: 140px; right: 140px; bottom: 320px;
    background: rgba(2, 14, 10, 0.86); border: 3px solid rgba(246, 200, 76, 0.5);
    border-radius: 40px; padding: 40px 56px; text-align: center;
    font-size: 58px; line-height: 1.4; font-weight: 600;
  }}
  .w {{ display: inline-block; margin: 0 10px; color: rgba(249, 246, 238, 0.65); }}
  .w.on {{
    background: #F6C84C; color: #05251A; padding: 4px 20px; border-radius: 18px;
  }}
  .prog-track {{
    position: absolute; left: 160px; right: 160px; bottom: 190px; height: 14px;
    background: rgba(246, 200, 76, 0.22); border-radius: 99px; overflow: hidden;
  }}
  .prog-fill {{ height: 100%; background: linear-gradient(90deg, #F6C84C, #FFE48F); width: 0%; }}
</style>
</head>
<body>
  <div class="frame"></div>
  <div class="top-bar">
    <div class="pill">Quran Media Corner</div>
    <div class="pill">Course 03 • Lesson 15</div>
  </div>
  <div class="stage" id="stage"></div>
  <div class="caption-bar" id="caption"></div>
  <div class="prog-track"><div class="prog-fill" id="prog"></div></div>

<script>
const CUES = {json.dumps(CUES)};
const DUR = {DURATION:.4f};
const KASRA = "{KASRA_IMG}";
const RAHMAH = "{RAHMAH_IMG}";

function renderRing(progress, innerHtml) {{
  const r = 520, c = 2 * Math.PI * r;
  const off = c * (1 - progress);
  const ang = progress * 2 * Math.PI - Math.PI / 2;
  const bx = 560 + r * Math.cos(ang), by = 560 + r * Math.sin(ang);
  return `
    <div class="ring-wrap">
      <svg class="ring-svg" viewBox="0 0 1120 1120">
        <circle cx="560" cy="560" r="${{r}}" fill="none" stroke="rgba(246,200,76,0.22)" stroke-width="14"/>
        <circle cx="560" cy="560" r="${{r}}" fill="none" stroke="#F6C84C" stroke-width="18"
                stroke-linecap="round" stroke-dasharray="${{c}}" stroke-dashoffset="${{off}}"/>
      </svg>
      <svg style="position:absolute;inset:0;width:100%;height:100%" viewBox="0 0 1120 1120">
        <circle cx="${{bx}}" cy="${{by}}" r="22" fill="#FFE48F"/>
      </svg>
      ${{innerHtml}}
    </div>`;
}}

window.renderFrame = (t) => {{
  const p = Math.min(1, Math.max(0, t / DUR));
  document.getElementById('prog').style.width = (p * 100).toFixed(3) + '%';

  let html = '';
  if (t < 19.85) {{
    html = renderRing(p, `<img class="medallion" src="${{KASRA}}"/>`) +
      `<div class="title-main">Kasra <span class="urdu">زیر</span></div>
       <div class="subtitle">Short Slanted Stroke Below • Crisp "ee" Sound</div>`;
  }} else if (t < 38.55) {{
    const active = t < 28.0 ? 0 : t < 31.25 ? 1 : t < 35.0 ? 2 : 3;
    const items = [['بِ','Bi'],['تِ','Ti'],['ثِ','Thi'],['مِ','Mi']];
    html = `<div class="title-main" style="margin-top:0">Repeat After Me</div>
      <div class="tiles" dir="rtl">
        ${{items.map((it, i) => `<div class="tile ${{i === active ? 'active' : ''}}">
          <div class="arabic">${{it[0]}}</div><div class="tile-lbl">${{it[1]}}</div></div>`).join('')}}
      </div>`;
  }} else if (t < 54.85) {{
    html = `<div class="ayah-box">
      <img class="ayah-bg" src="${{RAHMAH}}"/>
      <div class="arabic ayah-ar">بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ</div>
      <div class="ayah-en">“In the name of Allah, the Entirely Merciful, the Especially Merciful.”</div>
      <div class="ayah-ref">Surah Al-Fatihah • 1:1</div>
    </div>`;
  }} else if (t < 68.55) {{
    const revealed = t >= 62.25;
    html = renderRing(p, `<div style="text-align:center;padding:60px">
      <div style="font-size:64px;color:#FFE48F;font-weight:700">${{revealed ? 'ANSWER' : 'QUICK QUIZ'}}</div>
      <div style="font-size:96px;color:#F6C84C;font-weight:800;margin-top:36px">${{revealed ? 'Below the Letter!' : 'Above or Below?'}}</div>
      <div style="font-size:56px;color:#F9F6EE;margin-top:28px">${{revealed ? 'Crisp short "ee" sound' : 'Where is Kasra placed?'}}</div>
    </div>`);
  }} else {{
    html = renderRing(p, `<img class="medallion" src="${{KASRA}}"/>`) +
      `<div class="title-main">Quran Media Corner</div>
       <div class="subtitle">Next: Lesson 16 — Damma (Pesh)</div>`;
  }}
  document.getElementById('stage').innerHTML = html;

  let capHtml = '';
  for (const [s, e, words] of CUES) {{
    if (t >= s && t <= e) {{
      const idx = Math.min(words.length - 1, Math.floor(((t - s) / Math.max(0.01, e - s)) * words.length));
      capHtml = words.map((w, i) => `<span class="w ${{i === idx ? 'on' : ''}}">${{w}}</span>`).join('');
      break;
    }}
  }}
  document.getElementById('caption').innerHTML = capHtml;
}};

window.renderThumb = () => {{
  document.getElementById('caption').style.display = 'none';
  document.querySelector('.prog-track').style.display = 'none';
  document.getElementById('stage').innerHTML =
    `<div style="font-size:68px;letter-spacing:5px;color:#FFE48F;font-weight:800;text-transform:uppercase;margin-bottom:36px">Arabic Alphabet Course</div>` +
    renderRing(1, `<img class="medallion" src="${{KASRA}}"/>`) +
    `<div class="title-main" style="font-size:132px;margin-top:52px">Lesson 15: Kasra (Zer)</div>
     <div class="arabic" style="font-size:140px;color:#FFE48F;margin-top:28px">بِسْمِ ٱللَّهِ</div>`;
}};
</script>
</body>
</html>"""

def main():
    mp4_path = str(OUT_DIR / "Course 03 - Lesson 15 - Kasra (Zer) - Short.mp4")
    thumb_path = str(OUT_DIR / "Course 03 - Lesson 15 - Kasra (Zer) - Thumbnail.png")

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": W, "height": H})
        page.set_content(HTML, wait_until="load")
        page.evaluate("document.fonts.ready")

        page.evaluate("window.renderThumb()")
        page.screenshot(path=thumb_path, type="png")

        cmd = [
            "ffmpeg", "-y",
            "-f", "image2pipe", "-vcodec", "png", "-framerate", str(FPS), "-i", "-",
            "-i", AUDIO,
            "-map", "0:v", "-map", "1:a",
            "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p",
            "-c:a", "copy", "-movflags", "+faststart", "-shortest",
            mp4_path,
        ]
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for f in range(TOTAL_FRAMES):
            page.evaluate(f"window.renderFrame({f / FPS:.6f})")
            proc.stdin.write(page.screenshot(type="png"))
        proc.stdin.close()
        proc.wait()
        browser.close()

    if proc.returncode != 0:
        raise RuntimeError(f"FFmpeg failed with exit code {proc.returncode}")

if __name__ == "__main__":
    main()
