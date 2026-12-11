#!/usr/bin/env python3
"""Animate 02-back-in-line.png for 2.00 s (1080x1920 @ 30 fps): last voter walks forward and stands in line + breeze sway."""
from __future__ import annotations

from collections import deque
import math
from pathlib import Path
import random
import subprocess

from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "generated-images" / "02-back-in-line.png"
DST = ROOT / "generated-videos" / "02-back-in-line.mp4"

OUT_SIZE = (1080, 1920)
FPS = 30
DURATION = 2.0
N_FRAMES = round(DURATION * FPS)


def ease_in_out(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 0.5 - 0.5 * math.cos(math.pi * t)


def ease_out_cubic(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 1.0 - (1.0 - t) ** 3


def segment_person3_and_clean_bg(src: Image.Image) -> tuple[Image.Image, Image.Image, tuple[int, int, int, int]]:
    """Extract Person 3 (body only, excluding cast ground shadow) and build a textured clean background."""
    w, h = src.size
    px = src.load()

    x0, y0, x1, y1 = 240, 215, 920, 1625

    def is_cast_shadow(r: int, g: int, b: int, y: int) -> bool:
        return y >= 1320 and 130 <= r <= 185 and 95 <= g <= 145 and 70 <= b <= 118 and (r - b) < 72

    def is_bg_pixel(x: int, y: int, include_shadow: bool = True) -> bool:
        if y < 1255 and x < 506:
            return False
        if y >= 1255 and x < 245:
            return False
        r, g, b = px[x, y]
        if y < 808:
            return r >= 234 and g >= 200 and 155 <= b <= 179 and (r - b) >= 64
        if y < 964:
            return 196 <= r <= 238 and 144 <= g <= 194 and 94 <= b <= 145 and (r - b) >= 85
        is_sand = 198 <= r <= 223 and 152 <= g <= 182 and 112 <= b <= 142 and (r - g) < 52
        is_sun_left = y <= 1120 and x <= 520 and 234 <= r <= 250 and 202 <= g <= 220 and 158 <= b <= 178 and (r - b) >= 65
        is_sun_right = y <= 1120 and x >= 875 and 234 <= r <= 250 and 202 <= g <= 220 and 158 <= b <= 178 and (r - b) >= 65
        return is_sand or is_sun_left or is_sun_right or (include_shadow and is_cast_shadow(r, g, b, y))

    def flood_fg(include_shadow_in_bg: bool) -> set[tuple[int, int]]:
        bg_set: set[tuple[int, int]] = set()
        q: deque[tuple[int, int]] = deque()

        def seed(sx: int, sy: int) -> None:
            if x0 <= sx < x1 and y0 <= sy < y1 and (sx, sy) not in bg_set and is_bg_pixel(sx, sy, include_shadow_in_bg):
                bg_set.add((sx, sy))
                q.append((sx, sy))

        for x in range(x0, x1):
            seed(x, y0)
            seed(x, y1 - 1)
        for y in range(y0, y1):
            seed(x0, y)
            seed(x1 - 1, y)
        for y in range(250, 1250, 6):
            seed(512, y)
        # Seed courtyard left of Person 3 shadow tip (x=250..350, y=1320..1550)
        for sy in range(1320, 1550, 12):
            seed(250, sy)
        for sy in range(1250, 1440, 10):
            for sx in range(590, 690, 10):
                seed(sx, sy)

        while q:
            cx, cy = q.popleft()
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = cx + dx, cy + dy
                if x0 <= nx < x1 and y0 <= ny < y1 and (nx, ny) not in bg_set and is_bg_pixel(nx, ny, include_shadow_in_bg):
                    bg_set.add((nx, ny))
                    q.append((nx, ny))

        fg_candidates = {
            (x, y)
            for y in range(y0, y1)
            for x in range(x0, x1)
            if (x, y) not in bg_set and not (y < 1255 and x < 506) and not (y >= 1255 and x < 245)
        }
        fg_visited: set[tuple[int, int]] = set()
        best_comp: list[tuple[int, int]] = []
        for pt in fg_candidates:
            if pt in fg_visited:
                continue
            comp: list[tuple[int, int]] = []
            cq = deque([pt])
            fg_visited.add(pt)
            while cq:
                cx, cy = cq.popleft()
                comp.append((cx, cy))
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nb = (cx + dx, cy + dy)
                    if nb in fg_candidates and nb not in fg_visited:
                        fg_visited.add(nb)
                        cq.append(nb)
            if len(comp) > len(best_comp):
                best_comp = comp
        return set(best_comp)

    body_set = flood_fg(include_shadow_in_bg=True)
    # Strip any 1-3px horizontal dado-border artifacts sticking out well past the right kurta edge
    body_set = {
        (fx, fy)
        for (fx, fy) in body_set
        if not (fx > 865 and (798 <= fy <= 814 or 956 <= fy <= 970))
    }
    erase_set = flood_fg(include_shadow_in_bg=False) | body_set
    # Also erase the narrow sunlit cream floor triangle immediately left of Person 3's kurta (x=490..540, y=964..1250)
    for ry in range(964, 1250):
        for rx in range(490, 545):
            r, g, b = px[rx, ry]
            if r >= 230 and (r - b) >= 62:
                erase_set.add((rx, ry))

    bxs = [p[0] for p in body_set]
    bys = [p[1] for p in body_set]
    bx0, by0 = max(0, min(bxs) - 2), max(0, min(bys) - 2)
    bx1, by1 = min(w, max(bxs) + 3), min(h, max(bys) + 3)

    mask = Image.new("L", (w, h), 0)
    mpx = mask.load()
    for fx, fy in body_set:
        mpx[fx, fy] = 255
    soft_mask = mask.filter(ImageFilter.GaussianBlur(0.6))
    p3_full = src.convert("RGBA")
    p3_full.putalpha(soft_mask)
    pad_l, pad_r, pad_t, pad_b = 45, 20, 10, 20
    cb0 = (max(0, bx0 - pad_l), max(0, by0 - pad_t), min(w, bx1 + pad_r), min(h, by1 + pad_b))
    p3_sprite = p3_full.crop(cb0)

    # Reconstruct clean background using real mirrored courtyard/wall texture samples
    clean = src.copy()
    cpx = clean.load()
    rng = random.Random(101)

    fg_rows: dict[int, list[int]] = {}
    for fx, fy in erase_set:
        for dy in (-1, 0, 1):
            ry = fy + dy
            if y0 <= ry < y1:
                lst = fg_rows.setdefault(ry, [])
                for dx in (-2, -1, 0, 1, 2):
                    rx = fx + dx
                    if x0 <= rx < x1:
                        lst.append(rx)

    # Clean courtyard texture strip (x=210..405 is sunlit mottled sand on rows y=1260..1500, or x=885..938)
    for ry, xs_list in fg_rows.items():
        x_sorted = sorted(set(xs_list))
        runs: list[tuple[int, int]] = []
        rs = prev = x_sorted[0]
        for xv in x_sorted[1:]:
            if xv == prev + 1:
                prev = xv
            else:
                runs.append((rs, prev))
                rs = prev = xv
        runs.append((rs, prev))

        for rs, re in runs:
            if ry < 808:
                # Sample pure cream wall at x=508..526 (guaranteed clear of tree trunk & Person 2)
                for rx in range(rs, re + 1):
                    tx = 508 + ((rx * 7 + ry * 3) % 18)
                    sr, sg, sb = px[tx, ry]
                    jit = rng.randint(-2, 2)
                    cpx[rx, ry] = (
                        max(0, min(255, sr + jit)),
                        max(0, min(255, sg + jit)),
                        max(0, min(255, sb + jit)),
                    )
            elif ry < 964:
                # Sample clean dado band at x=890..938 on exact same row (preserves y=808..811 shading!)
                for rx in range(rs, re + 1):
                    tx = 892 + ((rx * 5 + ry) % 44)
                    sr, sg, sb = px[tx, ry]
                    jit = rng.randint(-2, 2)
                    cpx[rx, ry] = (
                        max(0, min(255, sr + jit)),
                        max(0, min(255, sg + jit)),
                        max(0, min(255, sb + jit)),
                    )
            else:
                # Courtyard: sample real mottled courtyard sand from untouched left/right zones on same row!
                for rx in range(rs, re + 1):
                    # Right strip x=890..938 is pure courtyard on all y >= 964 (except if x < 540 near top)
                    if ry >= 1265 and rx < 700:
                        # Mix untouched courtyard strip x=230..400 (on same row or mirrored)
                        tx = 230 + ((rx * 13 + ry * 5) % 165)
                        if px[tx, ry][0] < 185:
                            tx = 892 + (rx % 44)
                    else:
                        tx = 892 + ((rx * 11 + ry * 3) % 44)
                    sr, sg, sb = px[tx, ry]
                    # Keep uniform sand brightness (clamp sunlit anomaly)
                    if sr > 220 or sr < 198:
                        sr, sg, sb = 213, 169, 129
                    jit = rng.randint(-2, 2)
                    cpx[rx, ry] = (
                        max(0, min(255, sr + jit)),
                        max(0, min(255, sg + jit)),
                        max(0, min(255, sb + jit)),
                    )

    return clean, p3_sprite, cb0


def build_breeze_mesh(w: int, h: int, t_norm: float) -> list[tuple[tuple[int, int, int, int], tuple[float, ...]]]:
    xs = [0, 180, 260, 385, 520, 660, 770, 860, w]
    ys = [0, 60, 130, 185, 225, 1525, 1585, 1635, h]
    disp: dict[tuple[int, int], tuple[float, float]] = {}
    for iy, y in enumerate(ys):
        for ix, x in enumerate(xs):
            dx, dy = 0.0, 0.0
            if 260 <= x <= 770 and y <= 185:
                wx = math.sin(math.pi * (x - 200) / (840 - 200))
                wy_x = 1.0 - (y / 225.0)
                wy_y = math.sin(math.pi * y / 225.0)
                phase = t_norm * 2.0 * math.pi + x * 0.008 + y * 0.01
                dx = -(5.5 * math.sin(phase) + 1.8 * math.sin(2.0 * phase)) * wx * wy_x
                dy = -(2.4 * math.cos(phase)) * wx * wy_y
            elif 0 < x <= 260 and 1585 <= y < h:
                wx = math.sin(math.pi * x / 385.0)
                wy = math.sin(math.pi * (y - 1525) / (h - 1525))
                phase = t_norm * 2.0 * math.pi + x * 0.009
                dx = -(5.0 * math.sin(phase) + 1.5 * math.sin(2.0 * phase)) * wx * wy
                dy = -(1.5 * math.cos(phase)) * wx * wy
            disp[(ix, iy)] = (dx, dy)

    mesh = []
    for iy in range(len(ys) - 1):
        for ix in range(len(xs) - 1):
            x0, x1 = xs[ix], xs[ix + 1]
            y0, y1 = ys[iy], ys[iy + 1]
            dx00, dy00 = disp[(ix, iy)]
            dx01, dy01 = disp[(ix, iy + 1)]
            dx11, dy11 = disp[(ix + 1, iy + 1)]
            dx10, dy10 = disp[(ix + 1, iy)]
            mesh.append(((x0, y0, x1, y1), (
                x0 + dx00, y0 + dy00,
                x0 + dx01, y1 + dy01,
                x1 + dx11, y1 + dy11,
                x1 + dx10, y0 + dy10,
            )))
    return mesh


def warp_person3_legs(sprite: Image.Image, cb0: tuple[int, int, int, int], walk_t: float, settle_t: float) -> Image.Image:
    """Move left and right legs separately across the open transparent gap between calves (zero pinching)."""
    sw, sh = sprite.size
    ox, oy = cb0[0], cb0[1]

    y_hip = max(0, min(sh - 1, 1140 - oy))
    y_knee = max(y_hip + 1, min(sh - 1, 1275 - oy))
    y_foot = max(y_knee + 1, min(sh - 1, 1425 - oy))

    # Left leg sits around x<=605, empty transparent gap is x=612..660, right leg sits around x>=665
    x_l = max(1, min(sw - 4, 608 - ox))
    x_r = max(x_l + 2, min(sw - 2, 662 - ox))

    xs = [0, x_l, x_r, sw]
    ys = [0, y_hip, y_knee, y_foot, sh]

    walk_amp = 1.0 - ease_in_out(settle_t)
    step_swing = math.sin(walk_t * 3.0 * math.pi) * 8.0 * walk_amp
    settle_u = ease_in_out(settle_t)

    disp: dict[tuple[int, int], tuple[float, float]] = {}
    for iy, y in enumerate(ys):
        for ix, x in enumerate(xs):
            dx, dy = 0.0, 0.0
            if y >= y_knee:
                fw = 1.0 if y >= y_foot else 0.45
                if x <= x_l:
                    # Front left foot: gentle step swing, slight inward tuck
                    dx = -(step_swing * 0.6 + 14.0 * settle_u) * fw
                    dy = -(2.5 * abs(math.sin(walk_t * 3.0 * math.pi)) * walk_amp - 8.0 * settle_u) * fw
                else:
                    # Trailing right leg: steps forward & up to stand beside left foot
                    dx = (step_swing * 0.8 + 52.0 * settle_u) * fw
                    dy = (36.0 * settle_u) * fw
            disp[(ix, iy)] = (dx, dy)

    mesh = []
    for iy in range(len(ys) - 1):
        for ix in range(len(xs) - 1):
            x0, x1 = xs[ix], xs[ix + 1]
            y0, y1 = ys[iy], ys[iy + 1]
            dx00, dy00 = disp[(ix, iy)]
            dx01, dy01 = disp[(ix, iy + 1)]
            dx11, dy11 = disp[(ix + 1, iy + 1)]
            dx10, dy10 = disp[(ix + 1, iy)]
            mesh.append(((x0, y0, x1, y1), (
                x0 + dx00, y0 + dy00,
                x0 + dx01, y1 + dy01,
                x1 + dx11, y1 + dy11,
                x1 + dx10, y0 + dy10,
            )))
    return sprite.transform((sw, sh), Image.Transform.MESH, mesh, resample=Image.Resampling.BICUBIC)


def draw_cast_shadow(
    w: int, h: int,
    left_foot: tuple[float, float],
    right_foot: tuple[float, float],
    scale: float,
) -> Image.Image:
    """Draw a smooth rotated oval afternoon shadow angled back-left matching Person 1 and Person 2."""
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    lx, ly = left_foot
    rx, ry = right_foot

    # Center the diagonal shadow slightly behind & left of the midpoint between the two shoes
    mid_x = (lx + rx) * 0.5 - 68.0 * scale
    mid_y = (ly + ry) * 0.5 - 24.0 * scale

    sw = max(40, int(round(290 * scale)))
    sh = max(20, int(round(56 * scale)))
    ov = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    odraw = ImageDraw.Draw(ov)
    odraw.ellipse((4, 4, sw - 4, sh - 4), fill=(144, 110, 84, 155))
    # Rotate counter-clockwise so left end points slightly up-left (-19 deg) matching Person 2's shadow
    rot_ov = ov.rotate(-19.0, resample=Image.Resampling.BICUBIC, expand=True)
    layer.alpha_composite(rot_ov, (int(round(mid_x - rot_ov.width / 2)), int(round(mid_y - rot_ov.height / 2))))

    draw = ImageDraw.Draw(layer)
    for fx, fy in (left_foot, right_foot):
        draw.ellipse((fx - 32 * scale, fy - 7 * scale, fx + 32 * scale, fy + 13 * scale), fill=(130, 97, 72, 135))
    return layer.filter(ImageFilter.GaussianBlur(1.5))


def main() -> None:
    DST.parent.mkdir(parents=True, exist_ok=True)
    src = Image.open(SRC).convert("RGB")
    w, h = src.size

    clean_bg, p3_sprite, cb0 = segment_person3_and_clean_bg(src)
    print(f"Segmented Person 3 body: sprite={p3_sprite.size} at {cb0}")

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

    head_gx, head_gy = 670.0, 230.0
    rel_lx, rel_ly = head_gx - cb0[0], head_gy - cb0[1]

    orig_lf = (518.0, 1435.0)
    orig_rf = (745.0, 1572.0)

    for idx in range(N_FRAMES):
        t_norm = idx / N_FRAMES
        t_sec = idx / FPS

        mesh_bg = build_breeze_mesh(w, h, t_norm)
        bg_frame = clean_bg.transform((w, h), Image.Transform.MESH, mesh_bg, resample=Image.Resampling.BICUBIC).convert("RGBA")

        walk_p = min(1.0, t_sec / 1.55)
        move_u = ease_out_cubic(walk_p)
        settle_t = max(0.0, min(1.0, (t_sec - 1.05) / 0.60))
        settle_u = ease_in_out(settle_t)

        bob_amp = 1.0 - ease_in_out(max(0.0, min(1.0, (t_sec - 1.15) / 0.40)))
        step_bob = -5.5 * abs(math.sin(walk_p * 3.0 * math.pi)) * bob_amp

        p3_scale = 1.00 - 0.13 * move_u
        cur_hx = head_gx - 110.0 * move_u
        cur_hy = head_gy + 68.0 * move_u + step_bob

        lf_local_dx = 14.0 * settle_u
        lf_local_dy = -8.0 * settle_u
        rf_local_dx = -52.0 * settle_u
        rf_local_dy = -36.0 * settle_u

        lf_gx = cur_hx + (orig_lf[0] + lf_local_dx - head_gx) * p3_scale
        lf_gy = cur_hy + (orig_lf[1] + lf_local_dy - head_gy) * p3_scale
        rf_gx = cur_hx + (orig_rf[0] + rf_local_dx - head_gx) * p3_scale
        rf_gy = cur_hy + (orig_rf[1] + rf_local_dy - head_gy) * p3_scale

        shadow_layer = draw_cast_shadow(w, h, (lf_gx, lf_gy), (rf_gx, rf_gy), p3_scale)
        bg_frame = Image.alpha_composite(bg_frame, shadow_layer)

        p3_warped = warp_person3_legs(p3_sprite, cb0, walk_p, settle_t)
        new_w = max(2, round(p3_warped.width * p3_scale))
        new_h = max(2, round(p3_warped.height * p3_scale))
        p3_scaled = p3_warped.resize((new_w, new_h), Image.Resampling.LANCZOS)

        paste_x = int(round(cur_hx - rel_lx * p3_scale))
        paste_y = int(round(cur_hy - rel_ly * p3_scale))
        bg_frame.alpha_composite(p3_scaled, (paste_x, paste_y))

        cam_u = ease_in_out(idx / max(1, N_FRAMES - 1))
        z = 1.00 + 0.035 * cam_u
        cx = (0.50 - 0.015 * cam_u) * w
        cy = (0.50 - 0.01 * cam_u) * h
        cw = w / z
        ch = h / z
        x0 = max(0.0, min(w - cw, cx - cw / 2.0))
        y0 = max(0.0, min(h - ch, cy - ch / 2.0))

        out_rgb = bg_frame.convert("RGB").crop((x0, y0, x0 + cw, y0 + ch)).resize(OUT_SIZE, Image.Resampling.LANCZOS)
        proc.stdin.write(out_rgb.tobytes())

    proc.stdin.close()
    ret = proc.wait()
    if ret != 0:
        raise RuntimeError(f"ffmpeg failed with exit code {ret}")
    print(f"Wrote {DST} ({DURATION:.2f}s, {N_FRAMES} frames @ {FPS} fps, {OUT_SIZE[0]}x{OUT_SIZE[1]})")


if __name__ == "__main__":
    main()
