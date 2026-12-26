#!/usr/bin/env python3
"""Frame-check helper: contact sheet + dimension/audio probe for a render or image set.
Usage: scripts/frame-check.py video.mp4 [contact.jpg]
       scripts/frame-check.py slide1.jpg slide2.jpg ... (dimension check only)
"""
import json, subprocess, sys
from pathlib import Path

def probe(path: Path) -> dict:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "stream=codec_type,width,height,r_frame_rate", "-show_entries",
         "format=duration", "-of", "json", str(path)],
        check=True, capture_output=True, text=True).stdout
    return json.loads(out)

def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__); return 2
    first = Path(argv[0])
    info = probe(first)
    for s in info.get("streams", []):
        print(first.name, s.get("codec_type"), s.get("width"), "x", s.get("height"),
              s.get("r_frame_rate", ""))
    print("duration", info.get("format", {}).get("duration"))
    if first.suffix.lower() in {".mp4", ".mov", ".webm"}:
        contact = Path(argv[1]) if len(argv) > 1 else first.with_suffix(".contact.jpg")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(first),
                        "-vf", "fps=1,scale=540:-1,tile=4x4", "-frames:v", "1",
                        str(contact)], check=True)
        print("contact sheet:", contact)
    else:
        from PIL import Image
        for name in argv:
            with Image.open(name) as im:
                print(name, im.size, im.mode)
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
