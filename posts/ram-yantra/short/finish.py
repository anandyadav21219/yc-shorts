"""Composite timed, independently typeset overlays and encode the final Short."""
from __future__ import annotations

from array import array
from dataclasses import dataclass
from itertools import groupby
from math import ceil, exp, pi, sin
from pathlib import Path
import json
import subprocess
import tempfile
import wave

from PIL import Image, ImageDraw

from illustrate import CREAM, DARK, END, INK, MINT, ROOT, SHOTS, TEAL

FPS = 30
SIZE = (1080, 1920)


@dataclass(frozen=True)
class Label:
    scene: str
    in_time: float
    text: str
    x: int
    y: int
    size: int
    ink: str
    fill: str | None
    why: str
    latin: bool = False


# Coordinates use the plates’ 540 × 960 drawing grid.
LABELS = [
    Label("sun-question", .00, "सूरज कितना ऊपर?", 268, 171, 47, CREAM, None, "Above the Sun"),
    Label("wall-answer", 3.25, "इस दीवार पर", 264, 180, 40, INK, CREAM, "Above the masonry scale"),
    Label("jaipur", 5.16, "जंतर मंतर", 270, 166, 47, INK, None, "Open sky"),
    Label("jaipur", 5.70, "जयपुर", 270, 229, 28, TEAL, None, "Under the place name"),
    Label("circle", 7.02, "गोल दीवार", 264, 219, 38, INK, None, "Above the circular plan"),
    Label("pillar", 8.44, "बीच में खंभा", 264, 184, 40, INK, None, "Clear sky above the pillar"),
    Label("low-sun", 9.69, "सुबह", 131, 249, 43, INK, None, "Above the low Sun"),
    Label("morning-wall", 11.26, "छाया दीवार पर", 268, 197, 39, CREAM, INK, "Above the section"),
    Label("sun-rises", 12.75, "सूरज ऊपर", 357, 193, 39, INK, None, "To the right of the Sun"),
    Label("floor-landing", 14.77, "छाया फर्श पर", 270, 194, 41, CREAM, INK, "Above the section"),
    Label("floor-close", 15.94, "फर्श", 151, 343, 40, INK, None, "Above the magnified scale"),
    Label("tip", 17.49, "छाया का सिरा", 270, 296, 41, CREAM, INK, "On open masonry above the tip"),
    Label("notch", 19.45, "यह निशान", 272, 273, 40, CREAM, INK, "Above the graduations"),
    Label("altitude", 22.25, "सूरज का कोण", 257, 186, 42, INK, None, "Above the beam and angle arc"),
    Label("junction", 23.92, "दीवार", 360, 229, 34, INK, None, "Above the junction on the wall side"),
    Label("junction", 24.48, "फर्श", 189, 229, 34, INK, None, "Beside the wall label"),
    Label("junction-detail", 25.28, "ठीक यहाँ", 270, 297, 44, CREAM, INK, "Above the precise landing point"),
    Label("forty-five", 26.62, "45°", 273, 225, 99, MINT, None, "Above the true-scale drawing", True),
    Label("forty-five", 27.40, "सूरज की ऊँचाई", 273, 321, 31, CREAM, None, "Below the numerical reading"),
    Label("ram-name", 29.62, "राम यंत्र", 270, 181, 55, CREAM, None, "Open space above the instrument"),
    Label("nearer", 32.86, "खंभे के पास", 255, 219, 42, INK, None, "Above the overhead plate"),
    Label("up-or-down", 34.47, "सूरज ऊपर गया", 270, 194, 45, CREAM, None, "Above the test reading"),
    Label("up-or-down", 35.26, "या नीचे?", 270, 255, 45, MINT, None, "Below the first half of the question"),
    Label("comment", 37.01, "कमेंट में बताओ", 268, 370, 40, CREAM, INK, "Below the discussion icon"),
    Label("subscribe", 39.97, "व्हाय भाई", 273, 712, 49, CREAM, None, "Below the observatory illustration"),
    Label("subscribe", 41.05, "सब्सक्राइब करो", 273, 784, 34, DARK, MINT, "Centered under the channel name"),
]

# Precisely placed pulse marks make the landing point visible against the stone.
MARKS = {
    "answer": (2.11, 341, 449, False),
    "wall-answer": (3.50, 398, 524, False),
    "morning-wall": (11.51, 414, 523, False),
    "floor-landing": (14.96, 275, 667, False),
    "tip": (17.70, 310, 664, False),
    "notch": (19.72, 310, 664, False),
    "junction": (24.78, 406, 644, False),
    "junction-detail": (25.28, 343, 571, False),
    "forty-five": (26.30, 408, 672, True),
    "nearer": (33.05, 335, 574, False),
    "up-or-down": (34.94, 248, 670, True),
    "comment": (36.78, 295, 669, False),
}
TAPS = [(3.45, 662), (11.51, 480), (14.97, 575), (19.72, 707), (26.61, 830)]


def render_labels(workdir, root=ROOT, shots=SHOTS, labels=LABELS):
    folder = root / "caption-elements"
    folder.mkdir(exist_ok=True)
    shot_numbers = {name: i for i, (_, name, _, _) in enumerate(shots, 1)}
    counts = {}
    requests = []
    plan = [
        "# Timed overlay plan",
        "",
        "| Shot | Element | Text | In | Position | Look | Placement |",
        "|---|---|---|---:|---|---|---|",
    ]
    for label in labels:
        counts[label.scene] = counts.get(label.scene, 0) + 1
        n = shot_numbers[label.scene]
        file = folder / f"{n:02d}-{counts[label.scene]}-{label.scene}.png"
        requests.append({
            "file": str(file), "text": label.text, "size": label.size * 2,
            "foreground": label.ink, "background": label.fill, "latin": label.latin,
        })
        look = f"`{label.ink}` on `{label.fill}`" if label.fill else f"`{label.ink}` type"
        plan.append(f"| {n:02d} | {file.name} | {label.text} | {label.in_time:.2f} | "
                    f"{label.x/5.4:.0f}%, {label.y/9.6:.0f}% | {look} | {label.why} |")
    plan += ["", "Small teal or mint rings point to the shadow tip. The illustration supplies the ray, angle "
             "and scale beneath them. Words pop in briefly, hold, then leave on the cut."]
    (root / "captions.md").write_text("\n".join(plan) + "\n", encoding="utf-8")
    job = workdir / "labels.json"
    job.write_text(json.dumps(requests, ensure_ascii=False), encoding="utf-8")
    subprocess.run(
        ["swift", "-module-cache-path", str(workdir / "swift-cache"), str(ROOT / "render-text.swift"), str(job)],
        check=True,
    )
    return [(label, Image.open(spec["file"]).convert("RGBA")) for label, spec in zip(labels, requests)]


def tap_audio(file, taps=TAPS):
    sample_rate = 44100
    samples = array("h", [0]) * ceil(END * sample_rate)
    for time, pitch in taps:
        start = round(sample_rate * time)
        for i in range(round(sample_rate * .11)):
            t = i / sample_rate
            sound = .042 * min(1, t * 600) * exp(-47*t) * (
                .75*sin(2*pi*pitch*t) + .25*sin(2*pi*pitch*1.63*t)
            )
            samples[start + i] += round(sound * 32767)
    with wave.open(str(file), "wb") as stream:
        stream.setparams((1, 2, sample_rate, 0, "NONE", ""))
        stream.writeframes(samples.tobytes())


def ease(phase):
    phase = min(max(phase, 0), 1)
    return phase * phase * (3 - 2 * phase)


def pop_scale(elapsed):
    if elapsed < .16:
        return .79 + .27 * ease(elapsed / .16)
    return 1.06 - .06 * ease((elapsed - .16) / .12)


def paste_label(frame, art, label, time):
    elapsed = time - label.in_time
    if elapsed < 0:
        return
    scale = pop_scale(elapsed)
    if elapsed < .28:
        size = (round(art.width * scale), round(art.height * scale))
        art = art.resize(size, Image.Resampling.BICUBIC)
    xy = (label.x*2 - art.width//2, label.y*2 - art.height//2)
    frame.paste(art, xy, art)


def draw_mark(frame, scene, time, marks=MARKS):
    if scene not in marks:
        return
    start, x, y, night = marks[scene]
    phase = (time - start) / .54
    if not 0 <= phase < 1:
        return
    radius = 11 + 21 * ease(phase)
    stroke = Image.new("RGBA", (148, 148), (0, 0, 0, 0))
    rgb = (167, 225, 194) if night else (0, 102, 94)
    r = round(radius * 2)
    ImageDraw.Draw(stroke).ellipse((74-r, 74-r, 74+r, 74+r),
                                   outline=(*rgb, round(239*(1-phase))), width=5)
    frame.paste(stroke, (2*x - 74, 2*y - 74), stroke)


def draw_comment_icon(frame, center=(270, 276)):
    px, py = (round(2*v) for v in center)
    draw = ImageDraw.Draw(frame)
    draw.rounded_rectangle((px-48, py-35, px+48, py+31), radius=17, fill=TEAL)
    draw.polygon([(px-18, py+25), (px-24, py+46), (px+1, py+26)], fill=TEAL)
    for dx in (-22, 0, 22):
        draw.ellipse((px+dx-4, py-4, px+dx+4, py+4), fill=CREAM)


def compose(workdir, labels, *, shots=SHOTS, images=ROOT / "generated-images",
            voice=ROOT / "voice.mp3", out=ROOT / "ram-yantra-short.mp4",
            marks=MARKS, taps=TAPS, comment_at=(270, 276), camera=None):
    raw = workdir / "raw.mp4"
    tap = workdir / "marks.wav"
    tap_audio(tap, taps)
    by_scene = {scene: list(group) for scene, group in groupby(labels, key=lambda pair: pair[0].scene)}
    args = [
        "ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y",
        "-f", "rawvideo", "-pixel_format", "rgb24", "-video_size", f"{SIZE[0]}x{SIZE[1]}",
        "-framerate", str(FPS), "-i", "-", "-i", str(voice), "-i", str(tap),
        "-filter_complex", "[1:a]volume=0.7dB[n];[n][2:a]amix=inputs=2:normalize=0:duration=first[a]",
        "-map", "0:v:0", "-map", "[a]", "-c:v", "libx264", "-preset", "fast",
        "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
        "-color_primaries", "bt709", "-colorspace", "bt709", "-color_trc", "bt709",
        "-movflags", "+faststart", "-shortest", str(raw),
    ]
    with subprocess.Popen(args, stdin=subprocess.PIPE) as proc:
        for i, (start, name, _, _) in enumerate(shots, 1):
            stop = shots[i][0] if i < len(shots) else END
            end_frame = round(stop*FPS) if i < len(shots) else ceil(END*FPS)
            with Image.open(images / f"{i:02d}-{name}.png") as asset:
                plate = asset.convert("RGB")
            assert plate.size == SIZE
            for number in range(round(start*FPS), end_frame):
                time = number / FPS
                frame = plate.copy() if camera is None else camera(plate, name, time - start)
                draw_mark(frame, name, time, marks)
                if name == "comment" and time >= 36.77:
                    draw_comment_icon(frame, comment_at)
                for label, art in by_scene.get(name, []):
                    paste_label(frame, art, label, time)
                proc.stdin.write(frame.tobytes())
        proc.stdin.close()
        if proc.wait():
            raise RuntimeError("Final video encoding failed")
    raw.replace(out)
    print(out)


if __name__ == "__main__":
    # Put intermediate encoding on the same volume so the final rename is atomic.
    with tempfile.TemporaryDirectory(prefix=".ram-work-", dir=ROOT) as tmp:
        working = Path(tmp)
        compose(working, render_labels(working))
