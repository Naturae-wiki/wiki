"""Runge phenomenon: interpolating f(x) = 1 / (1 + 25 x²) on [−1, 1] with a polynomial of degree 10.

Through 11 equally spaced nodes the interpolant overshoots to almost 2 near the ends (maximum
error about 1.92); through the 11 Chebyshev nodes cos((2k + 1) π / 22) it stays within about 0.11.
The interpolants are evaluated with the Lagrange formula.
Used by content/numerical-analysis/core-algorithms/interpolation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/numerical-analysis/core-algorithms/interpolation-runge.py
"""
from math import cos, pi
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 620, 360
X0, X1, YB, YT = 70, 590, 300, 30   # plot box in pixels
YMIN, YMAX = -0.5, 2.1
N = 10


def f(x):
    return 1 / (1 + 25 * x * x)


def lagrange(nodes, x):
    total = 0.0
    for i, xi in enumerate(nodes):
        L = 1.0
        for j, xj in enumerate(nodes):
            if j != i:
                L *= (x - xj) / (xi - xj)
        total += f(xi) * L
    return total


def px(x):
    return round(X0 + (x + 1) / 2 * (X1 - X0))


def py(y):
    return round(YB - (y - YMIN) / (YMAX - YMIN) * (YB - YT))


equi = [-1 + 2 * k / N for k in range(N + 1)]
cheb = [cos((2 * k + 1) * pi / (2 * N + 2)) for k in range(N + 1)]
xs = [-1 + 2 * i / 240 for i in range(241)]
fine = [-1 + 2 * i / 4000 for i in range(4001)]     # the plotting grid is too coarse for the maximum
err_e = max(abs(lagrange(equi, x) - f(x)) for x in fine)
err_c = max(abs(lagrange(cheb, x) - f(x)) for x in fine)


def line(g, color, width, dash=""):
    pts = []
    for x in xs:
        p = (px(x), py(g(x)))
        if not pts or p != pts[-1]:
            pts.append(p)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    s = " ".join(f"{a},{b}" for a, b in pts)
    return f'<polyline points="{s}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
ticks = "".join(f"M{px(x)} {YB}v5" for x in (-1, -0.5, 0, 0.5, 1))
ticks += "".join(f"M{X0} {py(y)}h-5" for y in (-0.5, 0, 0.5, 1, 1.5, 2))
out.append(f'<path d="M{X0} {YT}V{YB}H{X1}{ticks}" stroke="{INK}" fill="none"/>')
out.append(f'<path d="M{X0} {py(0)}H{X1}" stroke="#d8d2c8"/>')
for x in (-1, -0.5, 0, 0.5, 1):
    lab = f"{x:g}".replace("-", "−")
    out.append(f'<text x="{px(x) - 4 * len(lab)}" y="{YB + 20}">{lab}</text>')
for y in (-0.5, 0, 0.5, 1, 1.5, 2):
    lab = f"{y:g}".replace("-", "−")
    out.append(f'<text x="{X0 - 10 - 8 * len(lab)}" y="{py(y) + 4}">{lab}</text>')
out.append(f'<text x="{(X0 + X1) // 2 - 4}" y="{YB + 42}" font-style="italic">x</text>')

out.append(line(lambda x: lagrange(equi, x), RED, 2, "7 4"))
out.append(line(lambda x: lagrange(cheb, x), BLUE, 2, "2 3"))
out.append(line(f, INK, 2.5))
for x in equi:
    out.append(f'<circle cx="{px(x)}" cy="{py(f(x))}" r="4" fill="{RED}"/>')
for x in cheb:
    a, b = px(x), py(f(x))
    out.append(f'<rect x="{a - 4}" y="{b - 4}" width="8" height="8" fill="none" stroke="{BLUE}" stroke-width="1.8"/>')

# legend
lx, ly = 232, 52
items = [(INK, "2.5", "", f"f(x) = 1 / (1 + 25x²)"),
         (RED, "2", "7 4", f"11 equally spaced nodes (●), max error {err_e:.2f}"),
         (BLUE, "2", "2 3", f"11 Chebyshev nodes (□), max error {err_c:.2f}")]
for k, (col, wd, dash, text) in enumerate(items):
    y = ly + 22 * k
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{lx} {y}h30" stroke="{col}" stroke-width="{wd}"{d}/>')
    out.append(f'<text x="{lx + 38}" y="{y + 4}">{text}</text>')
out.append(f'<text x="{X0 + 8}" y="{YT + 2}" font-size="12">degree-10 interpolants</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"max error: equispaced {err_e:.3f}, Chebyshev {err_c:.3f}")
