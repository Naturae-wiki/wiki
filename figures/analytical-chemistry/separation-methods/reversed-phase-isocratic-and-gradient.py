"""Left: log k against the organic fraction for five model solutes in reversed phase (log k = log kw - S phi).
Right: chromatograms at constant composition and with a linear gradient, computed from the same model.

Used by content/analytical-chemistry/separation-methods/liquid-chromatography.md
"""
import sys
from math import exp, log, log10, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

SOLUTES = {"A": (1.6, 3.2), "B": (2.2, 3.6), "C": (2.9, 4.0), "D": (3.6, 4.4), "E": (4.4, 4.8)}   # log kw, S
T0, PLATES, ISO, START, SLOPE = 1.0, 1e4, 0.55, 0.20, 0.075                                       # min, -, -, -, 1/min

fig = Svg(660, 390)
X, Y, W, H = 55, 330, 215, 270
px, py = lambda f: X + W * f, lambda v: Y - H * (v + 1) / 6
fig.text(X + W / 2, 25, "Retention and composition", 15, weight="bold")
fig.line(X, Y, X + W, Y)
fig.line(X, Y, X, Y - H)
for v in range(-1, 6):
    fig.line(X - 5, py(v), X, py(v))
    fig.text(X - 8, py(v) + 5, str(v).replace("-", "−"), 13, anchor="end")
for f in (0, 0.2, 0.4, 0.6, 0.8, 1):
    fig.line(px(f), Y, px(f), Y + 5)
    fig.text(px(f), Y + 20, f"{f:g}", 13)
for name, (a, s) in SOLUTES.items():
    end = min(1, (a + 1) / s)
    fig.line(px(0), py(a), px(end), py(a - s * end), INK, 1.8)
    fig.text(px(0.07), py(a - s * 0.07) - 7, name, 13, weight="bold")
fig.line(px(ISO), Y, px(ISO), py(4.2), RED, 1.4, "5 4")
fig.text(px(ISO), py(4.2) - 7, "φ = 0.55", 13, color=RED)
fig.text(X + W / 2, Y + 42, "organic fraction φ", 13)
fig.raw(f'<text transform="translate(17 {Y - H / 2}) rotate(-90)" font-size="13" text-anchor="middle" fill="{INK}">log k</text>')

X2, W2, TM = 320, 320, 18
sx = lambda t: X2 + W2 * t / TM
for mode, base, col, title in (("iso", 160, RED, "Constant φ = 0.55"), ("grad", 330, BLUE, "φ from 0.20, rising 0.075/min")):
    fig.text(X2 + W2 / 2, 25 if mode == "iso" else 222, title, 15, weight="bold")
    fig.line(X2, base, X2 + W2, base)
    for t in range(0, 19, 3):
        fig.line(sx(t), base, sx(t), base + 5)
        fig.text(sx(t), base + 19, str(t), 13)
    for name, (a, s) in SOLUTES.items():
        if mode == "iso":
            ke = 10 ** (a - s * ISO)
            t = T0 * (1 + ke)
        else:
            k0, b = 10 ** (a - s * START), s * SLOPE * T0
            t = T0 + T0 / b * log10(log(10) * b * k0 + 1)
            ke = k0 / (log(10) * b * k0 + 1)
        if t > TM:
            continue
        w = T0 * (1 + ke) / sqrt(PLATES)
        h = 1.6 / w
        fig.path([(sx(t + j * w / 3), base - h * exp(-(j / 3) ** 2 / 2)) for j in range(-11, 12)], col, 1.8)
        fig.text(sx(t), base - h - 7, name, 13, weight="bold")
fig.text(sx(18), 95, "E leaves at 59 min", 13, anchor="end")
fig.text(X2 + W2 / 2, Y + 42, "retention time / min", 13)
fig.save(__file__)
