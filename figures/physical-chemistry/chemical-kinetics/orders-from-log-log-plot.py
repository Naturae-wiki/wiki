"""Log-log plot of initial rates against concentration: the slope is the order of reaction.

Constructed rates (law v = 4.0 [NO]^2 [Cl2] with a few per cent of scatter) for 2 NO + Cl2 -> 2 NOCl,
with least-squares lines, and a dashed zero-order line for comparison.
Used by content/physical-chemistry/chemical-kinetics/rate-laws-and-reaction-order.md
"""
import sys
from math import log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

NO = [(0.010, 6.20e-6), (0.020, 2.36e-5), (0.040, 9.71e-5), (0.080, 3.78e-4)]        # [Cl2] = 0.015
CL2 = [(0.0075, 1.22e-5), (0.015, 2.36e-5), (0.030, 4.90e-5), (0.060, 9.30e-5)]      # [NO] = 0.020
X0, X1, Y0, Y1 = 90, 440, 350, 30
LX, LY = (-2.3, -1.0), (-5.5, -3.0)


def px(lx, ly):
    return X0 + (X1 - X0) * (lx - LX[0]) / (LX[1] - LX[0]), Y0 + (Y1 - Y0) * (ly - LY[0]) / (LY[1] - LY[0])


def fit(data):
    xs, ys = [log10(c) for c, _ in data], [log10(v) for _, v in data]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    s = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return s, my - s * mx, min(xs) - 0.08, max(xs) + 0.08


fig = Svg(660, 410)
fig.line(X0, Y0, X0, Y1)
fig.line(X0, Y0, X1, Y0)
for c in (0.005, 0.01, 0.02, 0.05, 0.1):
    x, y = px(log10(c), LY[0])
    fig.line(x, y, x, y + 5)
    fig.text(x, y + 21, f"{c:g}", 13)
for e in (-5, -4, -3):
    x, y = px(LX[0], e)
    fig.line(x - 5, y, x, y)
    fig.text(x - 9, y + 5, f"10^{{−{-e}}}", 13, anchor="end")
fig.text((X0 + X1) / 2, 396, "concentration varied / (mol/L), logarithmic scale")
fig.raw('<text transform="translate(28 190) rotate(-90)" font-size="14" fill="#2b2724" '
        'text-anchor="middle">initial rate / (mol/L per s), logarithmic scale</text>')

for data, color, dash, square in ((NO, RED, None, False), (CL2, BLUE, "9 5", True)):
    s, b, a, z = fit(data)
    print(f"slope {s:.3f}")
    fig.line(*px(a, s * a + b), *px(z, s * z + b), color, 2.2, dash)
    for c, v in data:
        x, y = px(log10(c), log10(v))
        if square:
            fig.rect(x - 4.5, y - 4.5, 9, 9, fill=color, stroke=color)
        else:
            fig.circle(x, y, 5, fill=color, stroke=color)
a, z = -2.2, -1.02
fig.line(*px(a, -5.35), *px(z, -5.35), GREEN, 2.2, "2 5")
sn, sc = fit(NO)[0], fit(CL2)[0]
for y, color, l1, l2 in ((62, RED, f"NO varied: slope {sn:.2f}", "second order"),
                         (132, BLUE, f"Cl_2 varied: slope {sc:.2f}", "first order"),
                         (326, GREEN, "slope 0, for comparison", "zero order")):
    fig.text(458, y, l1, color=color, anchor="start", weight="bold")
    fig.text(458, y + 19, l2, 13, anchor="start")
fig.save(__file__)
