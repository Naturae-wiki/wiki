"""Three-tier kinase cascade and the steepness of its response.

Left: the Raf-MEK-ERK cascade with the phosphatases that oppose each step. Right: steady-state
activity, as a share of each curve's own maximum, against the signal in units of its
half-maximal value, computed for
  one step:   s/(1+s)
  two steps:  s^2/(1+s+s^2), the doubly phosphorylated form
  cascade:    one-step kinase feeding two two-step kinases, gain 20 at each link
  zero order: Goldbeter-Koshland cycle with J = K_M/(total protein) = 0.05 for both enzymes
Used by content/cell-biology/cells-in-tissues/kinase-cascades.md
"""
import sys
from math import log, log10, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE


def one(s):
    return s / (1 + s)


def two(s):
    return s * s / (1 + s + s * s)


def cascade(s, g=20):
    return two(g * two(g * one(s)))


def zero(s, j=0.05):
    lo, hi = 0.0, 1.0
    for _ in range(60):
        w = (lo + hi) / 2
        if w * (j + 1 - w) < s * (1 - w) * (j + w):
            lo = w
        else:
            hi = w
    return lo


def solve(f, target):
    lo, hi = 1e-9, 1e9
    for _ in range(200):
        m = sqrt(lo * hi)
        lo, hi = (m, hi) if f(m) < target else (lo, m)
    return lo


CURVES = [("one step", one, OCHRE, "2 5"), ("two steps", two, GREEN, "9 5"),
          ("cascade", cascade, BLUE, None), ("zero order", zero, RED, "11 4 2 4")]
data = []
for name, f, col, dash in CURVES:
    top = f(1e9)
    e10, e50, e90 = (solve(f, q * top) for q in (0.1, 0.5, 0.9))
    data.append((name, f, col, dash, top, e50, e90 / e10))
    print(f"{name:10} max {top:.3f} EC50 {e50:.4f} EC90/EC10 {e90 / e10:.2f} n_H {log(81) / log(e90 / e10):.2f}"
          f"  at half and twice EC50: {f(e50 / 2) / top:.3f} {f(2 * e50) / top:.3f}")

fig = Svg(660, 400, font=13)
# left: the cascade
fig.text(135, 22, "Three cycles in a chain", 14, weight="bold")
ys = (110, 215, 320)
names = (("Raf", "Raf*"), ("MEK", "MEK-PP"), ("ERK", "ERK-PP"))
opp = ("switched off", "phosphatase", "phosphatase")
fig.text(135, 54, "Ras-GTP (signal)", color=BLUE)
fig.arrow(135, 60, 135, 84, BLUE)
for i, y in enumerate(ys):
    for x, s, fill in ((45, names[i][0], "none"), (225, names[i][1], "#dfe8ee")):
        fig.rect(x - 34, y - 15, 68, 30, fill=fill, rx=8)
        fig.text(x, y + 5, s, weight="bold" if x > 100 else None)
    fig.curved(82, y - 8, 135, y - 32, 188, y - 8, INK)
    fig.curved(188, y + 8, 135, y + 32, 82, y + 8, RED)
    fig.text(135, y + 38, opp[i], color=RED)
    if i:
        fig.text(135, y - 1, "2 ATP", 13)
for y in ys[:2]:
    fig.path([(225, y + 15), (225, y + 66), (135, y + 66)], BLUE, 1.6)
    fig.arrow(135, y + 66, 135, y + 81, BLUE)
fig.arrow(225, 335, 225, 366, BLUE)
fig.text(160, 383, "substrates, gene activity", color=BLUE)

# right: responses
X0, X1, Y0, Y1 = 335, 645, 330, 50
px = lambda u: X0 + (u + 1) / 2 * (X1 - X0)
py = lambda v: Y0 + v * (Y1 - Y0)
fig.text(490, 22, "Response at steady state", 14, weight="bold")
fig.line(X0, Y0, X1, Y0)
fig.line(X0, Y0, X0, Y1)
for v in (0.1, 0.5, 0.9):
    fig.line(X0, py(v), X1, py(v), "#cfc8bc", 1)
for v in (0, 0.1, 0.5, 0.9, 1):
    fig.line(X0 - 4, py(v), X0, py(v))
    fig.text(X0 - 8, py(v) + 4.5, f"{v:g}", anchor="end")
for t in (0.1, 0.2, 0.5, 1, 2, 5, 10):
    fig.line(px(log10(t)), Y0, px(log10(t)), Y0 + 4)
    fig.text(px(log10(t)), Y0 + 20, f"{t:g}")
fig.text(490, 372, "signal / half-maximal signal (log scale)")
for k, (name, f, col, dash, top, e50, ratio) in enumerate(data):
    pts = [(px(-1 + 2 * i / 70), py(f(e50 * 10 ** (-1 + 2 * i / 70)) / top)) for i in range(71)]
    fig.path(pts, col, 2.4, dash)
    y = 224 + 22 * k
    fig.line(502, y - 4, 536, y - 4, col, 2.4, dash)
    fig.text(542, y, f"{name}: {ratio:.{0 if ratio > 10 else 1}f}", anchor="start", color=col)
fig.text(502, 204, "EC_{90}/EC_{10}", anchor="start")
fig.save(__file__)
