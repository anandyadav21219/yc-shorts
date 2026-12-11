#!/usr/bin/env python3
"""Step 9: Render Devanagari PNG elements via CoreText and composite animated captions over the cut short."""
from __future__ import annotations

import glob
import json
import math
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from PIL import Image

ROOT = Path(__file__).resolve().parent
ELEM_DIR = ROOT / "caption-elements"
OUT = ROOT / "rbi-sona-statue-of-unity-short.mp4"
SIZE = (1080, 1920)
FPS = 30

INK = "#1C242D"
GOLD = "#F6C954"

# (shot_num, filename, text, in_time, px_pct, py_pct, size_pt, fg, bg)
ELEMENTS = [
    (1, "01-a-rbi-gold.png", "आरबीआई का सारा सोना", 0.00, 50, 20, 68, GOLD, INK),
    (3, "03-a-statue.png", "स्टैच्यू ऑफ़ यूनिटी", 2.75, 23, 22, 56, INK, None),
    (4, "04-a-where.png", "कहाँ तक?", 4.21, 78, 22, 66, GOLD, INK),
    (5, "05-a-waist.png", "कमर तक?", 5.59, 23, 28, 62, INK, GOLD),
    (6, "06-a-knee.png", "घुटने तक?", 6.49, 18, 31, 60, INK, GOLD),
    (7, "07-a-rbi.png", "आरबीआई", 8.11, 50, 15, 78, INK, None),
    (8, "08-a-880.png", "880 टन सोना", 9.20, 50, 21, 72, GOLD, INK),
    (9, "09-a-building.png", "बड़ी इमारत?", 11.34, 24, 24, 62, INK, None),
    (11, "11-a-gold.png", "पर सोना", 13.76, 50, 19, 76, GOLD, INK),
    (12, "12-a-dense.png", "19 गुना घना", 15.10, 64, 28, 68, INK, GOLD),
    (13, "13-a-box.png", "1 मीटर का बक्सा", 16.90, 50, 21, 68, INK, None),
    (14, "14-a-19t.png", "19 टन", 18.25, 50, 17, 78, GOLD, INK),
    (16, "16-a-lt12.png", "12 फ़ीट से कम", 21.70, 50, 26, 72, GOLD, INK),
    (17, "17-a-room.png", "एक छोटा कमरा", 23.05, 50, 26, 70, INK, None),
    (18, "18-a-182m.png", "182 मीटर", 24.58, 81, 13, 56, GOLD, INK),
    (20, "20-a-toe.png", "एक अँगूठा", 27.15, 21, 24, 64, GOLD, INK),
    (21, "21-a-12ft.png", "करीब 12 फ़ीट", 28.10, 69, 28, 64, INK, GOLD),
    (22, "22-a-allgold.png", "आरबीआई का सोना", 29.48, 28, 25, 58, INK, None),
    (24, "24-a-smaller.png", "अँगूठे से भी छोटा!", 32.03, 32, 26, 62, INK, GOLD),
    (25, "25-a-whybhai.png", "व्हाय भाई", 35.10, 31, 32, 86, INK, None),
    (25, "25-b-subscribe.png", "सब्सक्राइब करो", 35.95, 31, 41, 62, INK, GOLD),
]


def ease(p: float) -> float:
    p = min(max(p, 0.0), 1.0)
    return p * p * (3.0 - 2.0 * p)


def pop_scale(elapsed: float) -> float:
    if elapsed < 0.15:
        return 0.80 + 0.26 * ease(elapsed / 0.15)
    if elapsed < 0.26:
        return 1.06 - 0.06 * ease((elapsed - 0.15) / 0.11)
    return 1.00


def load_shot_windows() -> dict[int, tuple[float, float]]:
    plans = sorted(glob.glob(str(ROOT / "shots-*.md")))
    text = Path(plans[0]).read_text(encoding="utf-8")
    rows = re.findall(
        r"^\| (\d+) \| ([\d.]+) \| ([\d.]+) \|[^|]*\|[^|]*\| `shots/([^`]+)\.md` \|",
        text,
        re.M,
    )
    total = float(
        subprocess.check_output([
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", str(ROOT / "voice.mp3"),
        ]).strip()
    )
    starts = [float(s) for _, s, _, _ in rows]
    ends = starts[1:] + [total]
    return {int(n): (st, en) for (n, _, _, _), st, en in zip(rows, starts, ends)}


def render_elements(workdir: Path) -> dict[str, Image.Image]:
    ELEM_DIR.mkdir(exist_ok=True)
    specs = []
    for _shot, fname, text, _in, _px, _py, size_pt, fg, bg in ELEMENTS:
        specs.append({
            "file": str(ELEM_DIR / fname),
            "text": text,
            "size": size_pt,
            "foreground": fg,
            "background": bg,
            "latin": False,
        })
    job = workdir / "labels.json"
    job.write_text(json.dumps(specs, ensure_ascii=False), encoding="utf-8")
    subprocess.run([
        "swift", "-module-cache-path", str(workdir / "swift-cache"),
        str(ROOT / "render-text.swift"), str(job),
    ], check=True)
    return {spec["file"]: Image.open(spec["file"]).convert("RGBA") for spec in specs}


def main() -> None:
    if not OUT.exists():
        sys.exit(f"Missing base cut {OUT}; run make_short.py first")

    windows = load_shot_windows()
    with tempfile.TemporaryDirectory(prefix=".cap-work-", dir=ROOT) as tmp:
        workdir = Path(tmp)
        arts = render_elements(workdir)

        # Decode base cut raw RGB frames and re-encode with original audio stream copied
        raw_out = workdir / "captioned.mp4"
        dec = subprocess.Popen([
            "ffmpeg", "-nostdin", "-v", "error",
            "-i", str(OUT),
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-",
        ], stdout=subprocess.PIPE)
        enc = subprocess.Popen([
            "ffmpeg", "-nostdin", "-v", "error", "-y",
            "-f", "rawvideo", "-pix_fmt", "rgb24",
            "-s", f"{SIZE[0]}x{SIZE[1]}", "-r", str(FPS), "-i", "-",
            "-i", str(OUT),
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p",
            "-c:a", "copy", "-shortest", "-movflags", "+faststart",
            str(raw_out),
        ], stdin=subprocess.PIPE)

        frame_bytes = SIZE[0] * SIZE[1] * 3
        frame_idx = 0
        assert dec.stdout is not None and enc.stdin is not None
        while True:
            buf = dec.stdout.read(frame_bytes)
            if len(buf) < frame_bytes:
                break
            t = frame_idx / FPS
            frame = Image.frombytes("RGB", SIZE, buf)
            for shot_num, fname, _text, in_time, px_pct, py_pct, _sz, _fg, _bg in ELEMENTS:
                st, en = windows[shot_num]
                if not (st <= t < en) or t < in_time:
                    continue
                art = arts[str(ELEM_DIR / fname)]
                elapsed = t - in_time
                sc = pop_scale(elapsed)
                if elapsed < 0.26:
                    art = art.resize(
                        (max(1, round(art.width * sc)), max(1, round(art.height * sc))),
                        Image.Resampling.BICUBIC,
                    )
                cx = round(SIZE[0] * px_pct / 100.0)
                cy = round(SIZE[1] * py_pct / 100.0)
                frame.paste(art, (cx - art.width // 2, cy - art.height // 2), art)
            enc.stdin.write(frame.tobytes())
            frame_idx += 1

        enc.stdin.close()
        dec.wait()
        if dec.returncode or enc.wait():
            raise RuntimeError("Caption compositing failed")
        raw_out.replace(OUT)
        print(f"Captioned {frame_idx} frames -> {OUT}")


if __name__ == "__main__":
    main()
