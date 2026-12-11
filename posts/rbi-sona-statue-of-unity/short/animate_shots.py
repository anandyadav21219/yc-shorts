#!/usr/bin/env python3
"""Step 7: Convert selected still PNGs into duration-matched image-based MP4 clips."""
from __future__ import annotations

import glob
import math
from pathlib import Path
import re
import subprocess
import sys

from PIL import Image

ROOT = Path(__file__).resolve().parent
IMG_DIR = ROOT / "generated-images"
VID_DIR = ROOT / "generated-videos"
SIZE = (1080, 1920)
FPS = 30

# (shot_name, start_zoom, end_zoom, start_cx, end_cx, start_cy, end_cy)
# Badge shots (08, 12, 14, 16, 18) and exact comparison diagrams stay crisp stills.
MOTION_SPECS = {
    "01-vault-gold": (1.00, 1.08, 0.50, 0.50, 0.52, 0.54),
    "02-melt-pour": (1.08, 1.08, 0.50, 0.50, 0.44, 0.56),
    "03-plaza-gold": (1.08, 1.00, 0.50, 0.50, 0.62, 0.48),
    "07-vault-door": (1.00, 1.08, 0.50, 0.50, 0.54, 0.52),
    "09-city-tower": (1.07, 1.07, 0.50, 0.50, 0.58, 0.42),
    "10-building-up": (1.07, 1.00, 0.50, 0.50, 0.60, 0.46),
    "11-density-turn": (1.00, 1.06, 0.50, 0.53, 0.52, 0.54),
    "15-pour-mould": (1.00, 1.07, 0.50, 0.50, 0.48, 0.54),
    "19-monument-up": (1.08, 1.00, 0.50, 0.50, 0.60, 0.46),
    "20-statue-toe": (1.00, 1.06, 0.50, 0.48, 0.54, 0.56),
    "22-cube-meets-toe": (1.06, 1.00, 0.45, 0.50, 0.56, 0.52),
    "24-smaller-than-toe": (1.00, 1.06, 0.50, 0.48, 0.56, 0.56),
    "25-subscribe": (1.05, 1.00, 0.52, 0.50, 0.50, 0.48),
}


def ease_in_out(t: float) -> float:
    return 0.5 - 0.5 * math.cos(math.pi * max(0.0, min(1.0, t)))


def load_durations() -> dict[str, float]:
    plans = sorted(glob.glob(str(ROOT / "shots-*.md")))
    if not plans:
        sys.exit("No shots-*.md found")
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
    return {name: max(0.04, end - start) for (_, _, _, name), start, end in zip(rows, starts, ends)}


def render_clip(name: str, dur: float, spec: tuple[float, ...]) -> None:
    src = IMG_DIR / f"{name}.png"
    dst = VID_DIR / f"{name}.mp4"
    z0, z1, cx0, cx1, cy0, cy1 = spec
    n_frames = max(2, round(dur * FPS))
    exact_dur = n_frames / FPS

    with Image.open(src) as im:
        img = im.convert("RGB")
        w, h = img.size

        cmd = [
            "ffmpeg", "-y", "-v", "error",
            "-f", "rawvideo", "-pix_fmt", "rgb24",
            "-s", f"{SIZE[0]}x{SIZE[1]}", "-r", str(FPS),
            "-i", "pipe:0",
            "-t", f"{exact_dur:.3f}", "-an",
            "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
            str(dst),
        ]
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        assert proc.stdin is not None
        for idx in range(n_frames):
            u = ease_in_out(idx / max(1, n_frames - 1))
            z = z0 + (z1 - z0) * u
            cx = (cx0 + (cx1 - cx0) * u) * w
            cy = (cy0 + (cy1 - cy0) * u) * h
            cw = w / z
            ch = h / z
            x0 = max(0.0, min(w - cw, cx - cw / 2.0))
            y0 = max(0.0, min(h - ch, cy - ch / 2.0))
            frame = img.crop((x0, y0, x0 + cw, y0 + ch)).resize(SIZE, Image.Resampling.BICUBIC)
            proc.stdin.write(frame.tobytes())
        proc.stdin.close()
        ret = proc.wait()
        if ret != 0:
            raise RuntimeError(f"ffmpeg failed for {name} (exit {ret})")
    print(f"wrote {dst.name} ({exact_dur:.2f}s, {n_frames} frames)")


def main() -> None:
    VID_DIR.mkdir(exist_ok=True)
    durations = load_durations()
    for name, spec in MOTION_SPECS.items():
        if name not in durations:
            raise KeyError(f"{name} missing from shot table")
        render_clip(name, durations[name], spec)


if __name__ == "__main__":
    main()
