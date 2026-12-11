#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge and cut a 9:16 short from per-shot MP4 clips, still PNGs, and voice.

Usage: python3 tools/build/make_short.py posts/<slug>/short

Reads the shot table in shots-*.md (columns: # | start | on screen | words | picture | prompt file).
For each shot, uses generated-videos/<name>.mp4 if present (fitted to the measured duration,
raw audio stripped), otherwise falls back to generated-images/<name>.png. A shot missing both
is covered by holding the previous shot longer, and missing numbers are printed at the end.

If bg-audio.{mp3,wav,m4a} (or background.*) exists in the short folder, it is looped and mixed
at low volume (~8% gain / -22 dB) under voice.mp3 so the main narration stays clearly audible.
"""
import glob
import io
import os
import re
import subprocess
import sys
import tempfile

OUT_W, OUT_H, FPS = 1080, 1920, 30
BG_VOLUME = 0.08  # ~-22 dB so voice.mp3 stays clearly audible
BG_CANDIDATES = (
    "bg-audio.mp3", "bg-audio.wav", "bg-audio.m4a",
    "background.mp3", "background.wav", "background.m4a",
)


def probe_duration(path):
    """Return media duration in seconds using ffprobe."""
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", path,
    ])
    return float(out.strip())


def find_background_audio(folder):
    """Return the first optional background audio file in folder, or None."""
    for name in BG_CANDIDATES:
        path = os.path.join(folder, name)
        if os.path.exists(path):
            return path
    return None


def render_segment(src_path, kind, dur, out_mp4):
    """Normalize a single PNG or MP4 shot into a silent 1080x1920 30fps segment of dur seconds."""
    base_vf = (
        f"scale={OUT_W}:{OUT_H}:force_original_aspect_ratio=decrease:flags=lanczos,"
        f"pad={OUT_W}:{OUT_H}:(ow-iw)/2:(oh-ih)/2:color=0x1a2744,"
        f"setsar=1,format=yuv420p"
    )
    if kind == "mp4":
        src_dur = probe_duration(src_path)
        if src_dur < dur - 0.01:
            pad_sec = dur - src_dur + 0.05
            vf = f"{base_vf},tpad=stop_mode=clone:stop_duration={pad_sec:.3f},setpts=PTS-STARTPTS"
        else:
            vf = f"{base_vf},setpts=PTS-STARTPTS"
        cmd = [
            "ffmpeg", "-y", "-v", "error",
            "-i", src_path,
            "-vf", vf, "-r", str(FPS), "-t", f"{dur:.3f}", "-an",
            "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
            out_mp4,
        ]
    else:
        cmd = [
            "ffmpeg", "-y", "-v", "error",
            "-loop", "1", "-i", src_path,
            "-vf", base_vf, "-r", str(FPS), "-t", f"{dur:.3f}", "-an",
            "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
            out_mp4,
        ]
    subprocess.check_call(cmd)


def main(folder):
    plans = sorted(glob.glob(os.path.join(folder, "shots-*.md")))
    if not plans:
        sys.exit("no shots-*.md in %s" % folder)
    text = io.open(plans[0], encoding="utf-8").read()
    rows = re.findall(
        r"^\| (\d+) \| ([\d.]+) \| ([\d.]+) \|[^|]*\|[^|]*\| `shots/([^`]+)\.md` \|",
        text,
        re.M,
    )
    if not rows:
        sys.exit("could not parse the shot table in %s" % plans[0])

    imgdir = os.path.join(folder, "generated-images")
    viddir = os.path.join(folder, "generated-videos")
    voice = os.path.join(folder, "voice.mp3")
    total = probe_duration(voice)

    # Start time of each shot, and the end of the last one = voice length
    starts = [float(s) for _, s, _, _ in rows]
    ends = starts[1:] + [total]

    segments, missing = [], []
    video_count, image_count = 0, 0
    for (num, _s, _d, name), start, end in zip(rows, starts, ends):
        mp4 = os.path.join(viddir, "%s.mp4" % name)
        png = os.path.join(imgdir, "%s.png" % name)
        dur = max(0.04, end - start)
        if os.path.exists(mp4):
            segments.append([mp4, "mp4", dur])
            video_count += 1
        elif os.path.exists(png):
            segments.append([png, "png", dur])
            image_count += 1
        else:
            missing.append(int(num))
            if segments:
                segments[-1][2] += dur
            else:
                segments.append([None, None, dur])

    if segments and segments[0][0] is None:
        nxt = next(((p, k) for p, k, _ in segments if p), None)
        if not nxt:
            sys.exit("no videos or images found in %s" % folder)
        segments[0][0], segments[0][1] = nxt

    slug = os.path.basename(os.path.dirname(os.path.abspath(folder)))
    out = os.path.join(folder, "%s-short.mp4" % slug)
    bg_audio = find_background_audio(folder)

    with tempfile.TemporaryDirectory() as tmpdir:
        concat = os.path.join(tmpdir, "concat.txt")
        with io.open(concat, "w", encoding="utf-8") as fh:
            for idx, (src_path, kind, dur) in enumerate(segments, 1):
                seg_mp4 = os.path.join(tmpdir, f"seg_{idx:03d}.mp4")
                render_segment(src_path, kind, dur, seg_mp4)
                fh.write(f"file '{os.path.abspath(seg_mp4)}'\n")

        cmd = [
            "ffmpeg", "-y", "-v", "error",
            "-f", "concat", "-safe", "0", "-i", concat,
            "-i", voice,
        ]
        if bg_audio:
            cmd.extend([
                "-stream_loop", "-1", "-i", bg_audio,
                "-filter_complex",
                f"[2:a]volume={BG_VOLUME}[bg];[1:a][bg]amix=inputs=2:duration=first:normalize=0[aout]",
                "-map", "0:v", "-map", "[aout]",
            ])
        else:
            cmd.extend(["-map", "0:v", "-map", "1:a"])

        cmd.extend([
            "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k",
            "-t", f"{total:.3f}", "-movflags", "+faststart", out,
        ])
        subprocess.check_call(cmd)

    got = probe_duration(out)
    print("wrote %s" % out)
    print("voice %.2f s -> video %.2f s" % (total, got))
    print(
        "shots in table: %d   mp4 clips: %d   still pngs: %d"
        % (len(rows), video_count, image_count)
    )
    print(
        "background audio: %s"
        % (f"{os.path.basename(bg_audio)} (volume={BG_VOLUME})" if bg_audio else "none")
    )
    print("MISSING SHOTS: %s" % (missing if missing else "none"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else sys.exit(__doc__))
