"""Work out when each spoken phrase starts and ends in a voice clip, from its pauses.

Usage: python3 tools/build/align.py posts/<slug>/clip-1
Needs voice.mp3 and script.txt (the exact text of that clip) in the folder. Writes timings.txt there:
start, end, length, a paragraph-end mark and the phrase. It matches pauses to the script's punctuation by
length, so a wrong or changed take shows up as a high cost. It does not listen to the words.
"""
import math
import re
import subprocess
import sys
import unicodedata
from pathlib import Path


def syllables(s):
    s = unicodedata.normalize("NFC", s)
    n = 0
    for i, c in enumerate(s):
        if "अ" <= c <= "ह" or "क़" <= c <= "य़":
            if not (i + 1 < len(s) and s[i + 1] == "्"):
                n += 1
    return max(n, 1)


def main(folder):
    voice, script = folder / "voice.mp3", folder / "script.txt"
    end = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(voice)],
                               capture_output=True, text=True, check=True).stdout)
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(voice), "-af", "silencedetect=n=-38dB:d=0.12", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    segs, p = [], 0.0
    for a, b in zip(starts, ends + [end]):
        if a > p + 0.02:
            segs.append((p, a))
        p = b
    if end - p > 0.1:
        segs.append((p, end))

    phrases = []
    for para in script.read_text().strip().split("\n\n"):
        parts = [x.strip() for x in re.findall(r"[^।…,?]+[।…,?]*", para) if x.strip()]
        phrases += [(x, k == len(parts) - 1) for k, x in enumerate(parts)]

    rate = sum(b - a for a, b in segs) / sum(syllables(x) for x, _ in phrases)
    n, m, inf = len(phrases), len(segs), 1e18
    best = [[inf] * (m + 1) for _ in range(n + 1)]
    back = {}
    best[0][0] = 0
    for i in range(n):
        for j in range(m):
            if best[i][j] >= inf:
                continue
            for di in range(1, 5):
                if i + di > n:
                    break
                expect = sum(syllables(x) for x, _ in phrases[i:i + di]) * rate
                for dj in range(1, 6):
                    if j + dj > m:
                        break
                    length = sum(b - a for a, b in segs[j:j + dj])
                    cost = math.log(length / expect) ** 2 * expect + 0.04 * (di - 1) + 0.05 * (dj - 1)
                    gap = segs[j + dj][0] - segs[j + dj - 1][1] if j + dj < m else 0.5
                    if phrases[i + di - 1][1]:
                        cost += max(0, 0.42 - gap) * 1.5
                    if any(x[1] for x in phrases[i:i + di - 1]):
                        cost += 1
                    if best[i][j] + cost < best[i + di][j + dj]:
                        best[i + di][j + dj] = best[i][j] + cost
                        back[(i + di, j + dj)] = (i, j)
    if best[n][m] >= inf:
        sys.exit("No match between the pauses and the script")

    i, j, rows = n, m, []
    while (i, j) != (0, 0):
        a, b = back[(i, j)]
        rows.append((segs[b][0], segs[j - 1][1], " ".join(x for x, _ in phrases[a:i]), phrases[i - 1][1]))
        i, j = a, b
    rows.reverse()
    out = [f"# phrases {n}, voice pieces {m}, cost per phrase {best[n][m] / n:.3f}, length {end:.1f} s"]
    out += [f"{a:7.2f} {b:7.2f} {b - a:5.2f}  {'¶' if last else ' '} {x}" for a, b, x, last in rows]
    (folder / "timings.txt").write_text("\n".join(out) + "\n")
    print(folder.name, out[0])


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for arg in sys.argv[1:]:
        main(Path(arg))
