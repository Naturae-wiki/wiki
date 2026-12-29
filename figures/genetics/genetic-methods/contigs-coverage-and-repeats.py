"""Left: expected number of contigs, N exp(-C(1 - T/L)), against coverage C for a repeat-free genome of
4 Mb, with short reads (150 bases, overlap 50) and long reads (15 kb, overlap 1.5 kb).
Right: a genome with three copies of a repeat R, and the graph obtained when reads are shorter than R.

Used by content/genetics/genetic-methods/genome-assembly.md
"""
import sys
from math import exp, log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 370)
G = 4e6
X0, Y0, W, H, CMAX, DEC = 62, 306, 240, 240, 20, 5
fig.text(178, 24, "Contigs without repeats", 15, weight="bold")
fig.line(X0, Y0, X0 + W, Y0)
fig.line(X0, Y0, X0, Y0 - H)
for c in (0, 5, 10, 15, 20):
    x = X0 + W * c / CMAX
    fig.line(x, Y0, x, Y0 + 5)
    fig.text(x, Y0 + 19, str(c), 13)
for d in range(DEC + 1):
    y = Y0 - H * d / DEC
    fig.line(X0 - 5, y, X0, y)
    fig.text(X0 - 9, y + 5, f"10^{d}" if d > 1 else ("1", "10")[d], 13, anchor="end")
fig.text(X0 + W / 2, 348, "coverage C", 13)
fig.text(X0 + 6, 54, "expected contigs", 13, anchor="start")
for L, T, color, dash in ((150, 50, RED, None), (15000, 1500, BLUE, "6 4")):
    pts = []
    for i in range(1, 101):
        c = CMAX * i / 100
        n = c * G / L * exp(-c * (1 - T / L))
        if 1 <= n <= 10 ** DEC:
            pts.append((X0 + W * c / CMAX, Y0 - H * log10(n) / DEC))
    fig.path(pts, color, 2, dash)
fig.text(212, 158, "150 bases", 14, RED, "start")
fig.text(74, 256, "15 kb", 14, BLUE, "start")

# right: genome bar and its collapsed graph
fig.text(500, 24, "Three copies of a repeat R", 15, weight="bold")
fig.text(350, 60, "genome", 13, anchor="start")
x = 350
for name in "ARBRCRD":
    w = 34 if name == "R" else 46
    fig.rect(x, 70, w, 24, fill="#e3c48f" if name == "R" else "#fff", width=1.3)
    fig.text(x + w / 2, 87, name, 14, weight="bold" if name == "R" else None)
    x += w
fig.line(389, 108, 441, 108, BLUE, 4)
fig.text(450, 113, "a long read spans R", 13, BLUE, "start")
fig.text(350, 146, "graph from reads shorter than R", 13, anchor="start")
cx, cy = 495, 240


def node(x, y, name):
    fig.rect(x - 20, y - 14, 40, 28, fill="#e3c48f" if name == "R" else "#fff", width=1.6)
    fig.text(x, y + 5, name, 15, weight="bold" if name == "R" else None)


def bend(x1, y1, qx, qy, x2, y2):
    fig.raw(f'<path d="M{x1},{y1}Q{qx},{qy} {x2},{y2}" fill="none" stroke="{INK}" stroke-width="1.6"/>')


node(cx, cy, "R")
node(385, cy, "A")
node(605, cy, "D")
node(cx, 174, "B")
node(cx, 306, "C")
fig.arrow(406, cy, 474, cy)
fig.arrow(516, cy, 584, cy)
for s, y in ((-1, 174), (1, 306)):               # loops R -> B -> R and R -> C -> R
    ye, yb = cy + 14 * s, y
    bend(cx + 14, ye, cx + 52, (ye + yb) / 2, cx + 25, yb - 3 * s)
    fig._head(cx + 21, yb + 1 * s, 2.4 * s, INK)
    bend(cx - 21, yb, cx - 52, (ye + yb) / 2, cx - 17, ye + 4 * s)
    fig._head(cx - 14, ye + 1 * s, 0.9 if s < 0 else -0.9, INK)
fig.text(500, 348, "A R B R C R D  or  A R C R B R D", 13)
fig.save(__file__)
