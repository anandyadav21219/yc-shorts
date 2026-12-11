#!/usr/bin/env python3
"""Animate falling water in 01-finger-under-tap.png for 2.00 s (1080x1920 @ 30 fps)."""
from __future__ import annotations

from collections import deque
import math
from pathlib import Path
import random
import subprocess

from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "generated-images" / "01-finger-under-tap.png"
DST = ROOT / "generated-videos" / "01-finger-under-tap.mp4"

OUT_SIZE = (1080, 1920)
FPS = 30
DURATION = 2.0
N_FRAMES = round(DURATION * FPS)


def is_cool_water(r: int, g: int, b: int) -> bool:
    return (r - b) < 28 and b > 115


def build_clean_plate_and_drops(src_img: Image.Image) -> tuple[Image.Image, list[Image.Image], list[tuple[int, int]]]:
    """Separate falling droplets (y in 944..1428) and cleanly inpaint the wall behind them."""
    w, h = src_img.size
    clean = src_img.copy()
    px = clean.load()
    orig_px = src_img.load()

    # 1. Find connected droplet blobs strictly in the wall/trough air gap below the finger
    x0_box, x1_box = 415, 578
    y0_box, y1_box = 944, 1428
    visited: set[tuple[int, int]] = set()
    raw_blobs: list[list[tuple[int, int]]] = []

    for y in range(y0_box, y1_box):
        for x in range(x0_box, x1_box):
            if (x, y) in visited:
                continue
            r, g, b = orig_px[x, y]
            if is_cool_water(r, g, b):
                q = deque([(x, y)])
                visited.add((x, y))
                pts: list[tuple[int, int]] = []
                while q:
                    cx, cy = q.popleft()
                    pts.append((cx, cy))
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nx, ny = cx + dx, cy + dy
                        if x0_box <= nx < x1_box and y0_box <= ny < y1_box and (nx, ny) not in visited:
                            nr, ng, nb = orig_px[nx, ny]
                            if is_cool_water(nr, ng, nb):
                                visited.add((nx, ny))
                                q.append((nx, ny))
                if len(pts) >= 25:
                    raw_blobs.append(pts)

    # Sort largest first so we pick crisp representative sprites
    raw_blobs.sort(key=len, reverse=True)

    # Extract RGBA sprites from the original image before painting over
    sprites: list[Image.Image] = []
    for pts in raw_blobs[:7]:
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        bx0, by0 = max(0, min(xs) - 2), max(0, min(ys) - 2)
        bx1, by1 = min(w, max(xs) + 3), min(h, max(ys) + 3)
        pt_set = set(pts)
        # Dilate by 1 px to keep soft border without warm halo
        mask = Image.new("L", (bx1 - bx0, by1 - by0), 0)
        mpx = mask.load()
        for cx, cy in pt_set:
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    mx, my = cx + dx - bx0, cy + dy - by0
                    if 0 <= mx < bx1 - bx0 and 0 <= my < by1 - by0:
                        r, g, b = orig_px[cx + dx, cy + dy]
                        if (r - b) < 42:
                            mpx[mx, my] = 255 if (dx == 0 and dy == 0) else max(mpx[mx, my], 160)
        crop = src_img.crop((bx0, by0, bx1, by1)).convert("RGBA")
        crop.putalpha(mask)
        sprites.append(crop)

    # 2. Build mask of all drop pixels (dilated by 2px horizontally to kill anti-aliased edge)
    erase_rows: dict[int, list[int]] = {}
    for pts in raw_blobs:
        for cx, cy in pts:
            for dy in (-1, 0, 1):
                ry = cy + dy
                if y0_box <= ry < y1_box:
                    s = erase_rows.setdefault(ry, [])
                    for dx in range(-3, 4):
                        rx = cx + dx
                        if x0_box - 4 <= rx < x1_box + 4:
                            s.append(rx)

    rng = random.Random(42)
    for ry, xs_list in erase_rows.items():
        x_set = sorted(set(xs_list))
        # Group contiguous horizontal runs
        runs: list[tuple[int, int]] = []
        start = prev = x_set[0]
        for xv in x_set[1:]:
            if xv == prev + 1:
                prev = xv
            else:
                runs.append((start, prev))
                start = prev = xv
        runs.append((start, prev))

        for rs, re in runs:
            # Sample 3px outside each end to get smooth warm wall/stone color
            ls = [orig_px[max(0, rs - k), ry] for k in range(2, 6)]
            rs_cols = [orig_px[min(w - 1, re + k), ry] for k in range(2, 6)]
            lc = tuple(sum(c[i] for c in ls) / len(ls) for i in range(3))
            rc = tuple(sum(c[i] for c in rs_cols) / len(rs_cols) for i in range(3))
            span = max(1, re - rs)
            for rx in range(rs, re + 1):
                t = (rx - rs) / span
                jitter = rng.randint(-2, 2)
                nr = max(0, min(255, int(lc[0] * (1 - t) + rc[0] * t + jitter)))
                ng = max(0, min(255, int(lc[1] * (1 - t) + rc[1] * t + jitter)))
                nb = max(0, min(255, int(lc[2] * (1 - t) + rc[2] * t + jitter)))
                px[rx, ry] = (nr, ng, nb)

    # Also return stream pixel coordinates (y=526..726, x=480..558) for flow animation
    stream_pts: list[tuple[int, int]] = []
    for y in range(526, 726):
        for x in range(480, 558):
            r, g, b = orig_px[x, y]
            if is_cool_water(r, g, b):
                stream_pts.append((x, y))

    return clean, sprites, stream_pts


def build_trough_water_mask(src_img: Image.Image) -> Image.Image:
    """Mask covering ONLY the dark slate-teal water surface inside the trough (excluding shirt sleeve)."""
    w, h = src_img.size
    px = src_img.load()
    mask = Image.new("L", (w, h), 0)
    mpx = mask.load()
    # From pixel inspection, water surface is y=1438..1508 and x=0..735 (sleeve starts past x~725)
    for y in range(1437, 1510):
        for x in range(0, 728):
            r, g, b = px[x, y]
            # Dark water or pale splash/ripple on water (exclude warm stone r - b > 26)
            if (r - b) < 24 and r < 225:
                mpx[x, y] = 255
    return mask.filter(ImageFilter.GaussianBlur(1.2))


def find_finger_splash_pts(src_img: Image.Image) -> list[tuple[int, int]]:
    """Bright icy splash highlights on top/bottom of finger (strictly avoiding purple ink & skin)."""
    px = src_img.load()
    pts: list[tuple[int, int]] = []
    for y in range(715, 938):
        for x in range(430, 558):
            r, g, b = px[x, y]
            # Bright pale-blue/white splash highlights only (never dark purple ink or warm skin)
            if (r - b) < 12 and r > 180 and b > 188:
                pts.append((x, y))
    return pts


def main() -> None:
    DST.parent.mkdir(parents=True, exist_ok=True)
    src = Image.open(SRC).convert("RGB")
    w, h = src.size
    orig_px = src.load()

    clean_bg, drop_sprites, stream_pts = build_clean_plate_and_drops(src)
    trough_mask = build_trough_water_mask(src)
    splash_pts = find_finger_splash_pts(src)

    # Pick 4 distinct sprite sizes: [0]=huge, [1]=large, [2]=tall, [3]=medium, [5]=small
    print(f"Extracted {len(drop_sprites)} droplet sprites, {len(stream_pts)} stream pixels")

    # Define 9 looping droplet trajectories from under the finger (y~915) to basin (y~1468)
    # Each tuple: (sprite_idx, x_start, x_end, phase_offset, speed_cycles_in_2s, scale)
    # With speed=2 cycles in 2.0s, loop is seamless at t=0 and t=2.0!
    drop_tracks = [
        (0, 472, 478, 0.05, 2, 0.92),
        (1, 495, 494, 0.30, 2, 0.96),
        (2, 488, 492, 0.55, 2, 0.88),
        (0, 496, 492, 0.80, 2, 0.85),
        (3, 456, 451, 0.18, 2, 0.95),
        (4 if len(drop_sprites) > 4 else 2, 460, 455, 0.68, 2, 0.90),
        (5 if len(drop_sprites) > 5 else 3, 536, 534, 0.42, 2, 0.95),
        (5 if len(drop_sprites) > 5 else 3, 540, 531, 0.92, 2, 0.85),
        (6 if len(drop_sprites) > 6 else 3, 434, 444, 0.52, 2, 0.90),
    ]

    # Impact times when main drops hit y~1465 (looping every 0.25 of 2s? No, speed=2 => each hits twice per 2s)
    main_hit_phases = [
        (0.05, 478),
        (0.30, 494),
        (0.55, 492),
        (0.80, 492),
        (0.18, 451),
        (0.68, 455),
    ]

    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{OUT_SIZE[0]}x{OUT_SIZE[1]}", "-r", str(FPS),
        "-i", "pipe:0",
        "-t", f"{DURATION:.2f}", "-an",
        "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p",
        str(DST),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    assert proc.stdin is not None

    for frame_idx in range(N_FRAMES):
        t_norm = frame_idx / N_FRAMES  # [0, 1) seamless 2-second cycle
        frame = clean_bg.copy()
        fpx = frame.load()

        # 1. Animate pouring tap stream: downward moving facet bands inside exact stream silhouette
        # 6 cycles in 2s -> smooth continuous downward pour
        flow_phase = t_norm * 6.0 * 2.0 * math.pi
        for sx, sy in stream_pts:
            r, g, b = orig_px[sx, sy]
            # Diagonal facet wave moving downward (sy increases as phase advances)
            wave = math.sin(sy * 0.13 - flow_phase + sx * 0.08)
            wave2 = math.sin(sy * 0.23 - flow_phase * 1.0 - sx * 0.11)
            delta = int(14 * wave + 8 * wave2)
            # Keep brighter crisp highlights slightly cool-tinted
            nr = max(0, min(255, r + delta - 2))
            ng = max(0, min(255, g + delta))
            nb = max(0, min(255, b + delta + 3))
            fpx[sx, sy] = (nr, ng, nb)

        # 2. Subtle shimmer on finger splash highlights (never touching purple ink)
        splash_wave = math.sin(t_norm * 6.0 * 2.0 * math.pi)
        for sx, sy in splash_pts:
            r, g, b = orig_px[sx, sy]
            d = int(10 * math.sin(sy * 0.18 - t_norm * 6.0 * 2.0 * math.pi + sx * 0.12))
            fpx[sx, sy] = (
                max(0, min(255, r + d)),
                max(0, min(255, g + d)),
                max(0, min(255, b + d + 2)),
            )

        # 3. Overlay expanding ripples & splash pops masked strictly to trough water surface
        water_overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        wdraw = ImageDraw.Draw(water_overlay)

        # Draw 4 continuous outward-expanding elliptical ripple rings around impact center (492, 1472)
        for ring_i in range(4):
            rp = (t_norm * 2.0 + ring_i * 0.25) % 1.0
            rx = 32 + rp * 235
            ry = 6 + rp * 26
            alpha = int(165 * (1.0 - rp) ** 1.3)
            lw = 3 if rp < 0.4 else 2
            wdraw.ellipse(
                (492 - rx, 1472 - ry, 492 + rx, 1472 + ry),
                outline=(226, 236, 240, alpha),
                width=lw,
            )

        # Mask the ripples cleanly to the trough water area so they never bleed onto stone/sleeve
        clipped_ripples = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        clipped_ripples.paste(water_overlay, (0, 0), trough_mask)
        frame = Image.alpha_composite(frame.convert("RGBA"), clipped_ripples)

        # 4. Splash pop droplets rising slightly above water surface on each main hit
        splash_layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        sdraw = ImageDraw.Draw(splash_layer)
        for offset, hx in main_hit_phases:
            # Hit occurs when drop reaches p=0..1 wrap (every 0.5 of t_norm since speed=2)
            # Age after impact in [0, 1)
            age = ((t_norm * 2.0 + offset) % 1.0)
            if age < 0.42:
                u = age / 0.42
                arc_y = 1465 - 28 * math.sin(u * math.pi)
                alpha = int(230 * (1.0 - u))
                for dx_dir, spread in ((-1, 22), (1, 20), (-0.45, 11), (0.5, 13)):
                    px_d = hx + dx_dir * spread * u
                    py_d = arc_y + (abs(dx_dir) * 8 * u)
                    rad = max(2.0, 4.5 * (1.0 - 0.5 * u))
                    sdraw.polygon(
                        [
                            (px_d, py_d - rad * 1.4),
                            (px_d + rad, py_d),
                            (px_d, py_d + rad * 1.2),
                            (px_d - rad, py_d),
                        ],
                        fill=(232, 240, 244, alpha),
                    )
        frame = Image.alpha_composite(frame, splash_layer)

        # 5. Draw falling extracted faceted droplets accelerating under gravity
        y_top = 918.0
        y_bot = 1464.0
        for s_idx, xs, xe, offset, cycles, scale in drop_tracks:
            sp = drop_sprites[s_idx]
            p = (t_norm * cycles + offset) % 1.0
            # Gravity curve: starts gentle, accelerates downward
            y_pos = y_top + (y_bot - y_top) * (0.28 * p + 0.72 * p * p)
            x_pos = xs + (xe - xs) * p
            # Subtle vertical stretch as drop speeds up
            sw = max(4, round(sp.width * scale * (0.96 + 0.06 * p)))
            sh = max(6, round(sp.height * scale * (0.92 + 0.16 * p)))
            sp_resized = sp.resize((sw, sh), Image.Resampling.BICUBIC)

            # Smooth fade-in just below finger (p < 0.08) and sink-in at water surface (p > 0.90)
            alpha_mul = 1.0
            if p < 0.08:
                alpha_mul = p / 0.08
            elif p > 0.90:
                alpha_mul = max(0.0, (1.0 - p) / 0.10)
            if alpha_mul < 0.999:
                r_ch, g_ch, b_ch, a_ch = sp_resized.split()
                a_ch = a_ch.point(lambda v: int(v * alpha_mul))
                sp_resized = Image.merge("RGBA", (r_ch, g_ch, b_ch, a_ch))

            paste_x = int(round(x_pos - sw / 2))
            paste_y = int(round(y_pos - sh / 2))
            frame.alpha_composite(sp_resized, (paste_x, paste_y))

        out_rgb = frame.convert("RGB").resize(OUT_SIZE, Image.Resampling.LANCZOS)
        proc.stdin.write(out_rgb.tobytes())

    proc.stdin.close()
    ret = proc.wait()
    if ret != 0:
        raise RuntimeError(f"ffmpeg failed with exit code {ret}")
    print(f"Wrote {DST} ({DURATION:.2f}s, {N_FRAMES} frames @ {FPS} fps, {OUT_SIZE[0]}x{OUT_SIZE[1]})")


if __name__ == "__main__":
    main()
