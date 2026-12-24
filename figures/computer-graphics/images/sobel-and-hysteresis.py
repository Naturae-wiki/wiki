"""Sobel magnitude, non-maximum suppression and hysteresis on an invented 11x11 image.
Used by content/computer-graphics/images/edge-detection-and-segmentation.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE
from math import atan2, hypot, pi

N = 11
HIGH, LOW = 200, 45
img = [[20] * N for _ in range(N)]
for y in range(3, 11):
    for x in range(2, 7):
        img[y][x] = 90 - max(0, y - 5) * 10 if x == 6 else 90
        if x == 5 and y > 5:
            img[y][x] = 90 - (y - 5) * 8
img[6][9] = 45

mag = [[0.0] * N for _ in range(N)]
ang = [[0.0] * N for _ in range(N)]
for y in range(1, N - 1):
    for x in range(1, N - 1):
        p = lambda i, j: img[y + j][x + i]
        gx = p(1, -1) + 2 * p(1, 0) + p(1, 1) - p(-1, -1) - 2 * p(-1, 0) - p(-1, 1)
        gy = p(-1, 1) + 2 * p(0, 1) + p(1, 1) - p(-1, -1) - 2 * p(0, -1) - p(1, -1)
        mag[y][x], ang[y][x] = hypot(gx, gy), atan2(gy, gx)

STEP = {0: (1, 0), 1: (1, 1), 2: (0, 1), 3: (-1, 1)}
kept = {}
for y in range(1, N - 1):
    for x in range(1, N - 1):
        dx, dy = STEP[round(ang[y][x] / (pi / 4)) % 4]
        m = mag[y][x]
        if m >= LOW and m >= mag[y + dy][x + dx] and m > mag[y - dy][x - dx]:
            kept[x, y] = "S" if m >= HIGH else "?"
stack = [k for k, v in kept.items() if v == "S"]
while stack:
    x, y = stack.pop()
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            if kept.get((x + i, y + j)) == "?":
                kept[x + i, y + j] = "w"
                stack.append((x + i, y + j))
kept = {k: "x" if v == "?" else v for k, v in kept.items()}

d = Diagram(860, 370)
W = 29


def grid(x0, w, title, label, fill, lo=1):
    d.text(x0 + (N - 2) * w / 2, 22, title, bold=True)
    for y in range(1, N - 1):
        for x in range(1, N - 1):
            d.box(x0 + (x - 1) * w, 42 + (y - 1) * w, w, w, label(x, y), fill=fill(x, y), stroke=GREY, lw=.7, size=12)


def pale(v, top):
    g = round(255 - 110 * min(1, v / top))
    return f"#{g:02x}{g:02x}{g:02x}"


grid(12, W, "image", lambda x, y: img[y][x], lambda x, y: pale(img[y][x] - 20, 70))
grid(298, W, "Sobel magnitude", lambda x, y: round(mag[y][x]) or "", lambda x, y: pale(mag[y][x], 300))
grid(584, W, "edges", lambda x, y: kept.get((x, y), ""),
     lambda x, y: {"S": PALE["blue"], "w": PALE["green"], "x": PALE["red"]}.get(kept.get((x, y)), "#ffffff"))
d.text(430, 335, f"S: strong, at least {HIGH}.   w: weak, at least {LOW}, joined to a strong pixel.   x: weak and isolated, rejected.", size=13)
d.text(430, 357, "Interior pixels only; blank means zero; darker shading means a larger value.", size=13)
d.save(__file__)
