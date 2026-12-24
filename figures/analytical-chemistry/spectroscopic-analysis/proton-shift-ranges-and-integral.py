"""Typical proton shift ranges, and the computed schematic proton spectrum of methoxypropanone with its integral.

Used by: analytical-chemistry/spectroscopic-analysis/nmr-spectroscopy
"""
import sys
from math import cos, exp, pi, radians, comb
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 470, font=13)
X = lambda d: 50 + (12.5 - d) / 12.5 * 570  # shift axis runs right to left

RANGES = [("COOH", 10, 12, RED), ("CHO", 9, 10, RED), ("ring CH (benzene type)", 6.5, 8.2, BLUE), ("C=CH", 4.6, 6.5, BLUE),
          ("CH next to O", 3.3, 4.5, OCHRE), ("CH next to C=O", 2.0, 2.6, GREEN), ("alkyl CH", 0.8, 1.7, GREEN)]
fig.text(330, 20, "Usual ranges of proton shifts", weight="bold")
for k, (name, lo, hi, c) in enumerate(RANGES):
    y = 44 + 22 * k
    fig.rect(X(hi), y - 6, X(lo) - X(hi), 12, fill=c, stroke=c)
    if k < 4:
        fig.text(X(lo) + 8, y + 5, name, anchor="start")
    else:
        fig.text(X(hi) - 8, y + 5, name, anchor="end")

# spectrum: Lorentzian lines, area proportional to the number of protons
PEAKS = [(4.0, 2, "CH_2: 2 H"), (3.4, 3, "OCH_3: 3 H"), (2.2, 3, "COCH_3: 3 H")]
W = 0.035
S = lambda d: sum(n * W * W / ((d - p) ** 2 + W * W) for p, n, _ in PEAKS)
BASE = 415
fig.text(60, 222, "CH_3–O–CH_2–CO–CH_3", anchor="start", weight="bold")
fig.text(60, 242, "(schematic spectrum)", anchor="start")
ds = sorted({12.5 * i / 40 for i in range(41)} | {p + W * u for p, *_ in PEAKS
            for u in (-6, -4, -3, -2, -1.5, -1, -.6, -.3, 0, .3, .6, 1, 1.5, 2, 3, 4, 6)}, reverse=True)
fig.path([(X(d), BASE - 32 * S(d)) for d in ds], width=1.6)
# integral: a step at every line, height proportional to the number of protons
y, pts = 395, [(X(5.2), 395)]
for p, n, name in PEAKS:
    pts += [(X(p + .12), y), (X(p - .12), y - 17 * n)]
    y -= 17 * n
pts.append((X(1.2), y))
fig.path(pts, color=RED, width=1.6, dash="6 3")
fig.text(X(1.2) + 4, y + 18, "integral", color=RED, anchor="start")
fig.text(X(4.0) - 14, 335, "CH_2: 2 H", anchor="end")
fig.text(X(3.4) - 10, 300, "OCH_3: 3 H", anchor="end")
fig.text(X(2.2) + 10, 312 + 40, "COCH_3: 3 H", anchor="start")
fig.line(X(0), BASE, X(0), BASE - 32, dash="3 3")
fig.text(X(0), BASE - 38, "TMS")
fig.line(X(12.5), BASE + 6, X(0), BASE + 6)
for t in range(0, 13, 2):
    fig.line(X(t), BASE + 6, X(t), BASE + 12)
    fig.text(X(t), BASE + 28, str(t))
fig.text(335, BASE + 48, "chemical shift δ / ppm")
fig.text(50, BASE + 48, "← less shielded", anchor="start")
fig.text(630, BASE + 48, "more shielded →", anchor="end")
fig.save(__file__)
