#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cut a 16:9 long video from the still images + voice of one clip.

Usage: python3 tools/build/make_long.py posts/<slug>/clip-N

Reads the shot table in shots-*.md (columns: # | start | length | words | picture | prompt link),
takes the matching PNG out of final-images/, holds each one for its measured time, and muxes
voice.mp3 over the top. Output: posts/<slug>/<slug>.mp4, 1920 x 1080, 30 fps, H.264 + AAC.

A shot whose PNG is missing is covered by holding the previous shot longer, and the missing
numbers are printed at the end, so a part-finished run still gives a watchable cut.
"""
import io, os, re, subprocess, sys, glob

OUT_W, OUT_H, FPS = 1920, 1080, 30
PAD = "0x1a2744"          # ink-navy, same as the shorts builder

ROW = re.compile(r"^\|\s*(\d+)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)\s*\|.*?\]\(shots/([^)]+)\.md\)\s*\|", re.M)

def dur_of(path):
    return float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", path]).strip())

def main(folder):
    folder = folder.rstrip("/")
    plans = sorted(glob.glob(os.path.join(folder, "shots-*.md")))
    if not plans:
        sys.exit("no shots-*.md in %s" % folder)
    rows = ROW.findall(io.open(plans[0], encoding="utf-8").read())
    if not rows:
        sys.exit("could not parse the shot table in %s" % plans[0])

    imgdir = os.path.join(folder, "final-images")
    voice = os.path.join(folder, "voice.mp3")
    if not os.path.exists(voice):
        sys.exit("no voice.mp3 in %s" % folder)
    total = dur_of(voice)

    starts = [float(s) for _, s, _, _ in rows]
    ends = starts[1:] + [total]

    segments, missing = [], []
    for (num, _s, _d, name), start, end in zip(rows, starts, ends):
        png = os.path.join(imgdir, "%s.png" % name)
        dur = max(end - start, 0.04)
        if os.path.exists(png):
            segments.append([png, dur])
        else:
            missing.append(int(num))
            if segments:
                segments[-1][1] += dur
            else:
                segments.append([None, dur])
    if not segments:
        sys.exit("nothing to cut")
    if segments[0][0] is None:
        nxt = next((p for p, _ in segments if p), None)
        if not nxt:
            sys.exit("no images at all in %s" % imgdir)
        segments[0][0] = nxt

    concat = os.path.join(folder, ".concat.txt")
    with io.open(concat, "w", encoding="utf-8") as fh:
        for png, dur in segments:
            fh.write(u"file '%s'\n" % os.path.abspath(png))
            fh.write(u"duration %.3f\n" % dur)
        fh.write(u"file '%s'\n" % os.path.abspath(segments[-1][0]))

    slug = os.path.basename(os.path.dirname(os.path.abspath(folder)))
    out = os.path.join(os.path.dirname(os.path.abspath(folder)), "%s.mp4" % slug)
    vf = ("scale=%d:%d:force_original_aspect_ratio=decrease:flags=lanczos,"
          "pad=%d:%d:(ow-iw)/2:(oh-ih)/2:color=%s,format=yuv420p"
          % (OUT_W, OUT_H, OUT_W, OUT_H, PAD))
    subprocess.check_call([
        "ffmpeg", "-y", "-v", "error",
        "-f", "concat", "-safe", "0", "-i", concat,
        "-i", voice,
        "-vf", vf, "-r", str(FPS),
        "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k",
        "-shortest", "-movflags", "+faststart", out])
    os.remove(concat)

    print("wrote %s" % out)
    print("voice %.2f s -> video %.2f s" % (total, dur_of(out)))
    print("shots in table: %d   images used: %d" % (len(rows), len(rows) - len(missing)))
    print("MISSING IMAGES: %s" % (missing if missing else "none"))

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else sys.exit(__doc__))
