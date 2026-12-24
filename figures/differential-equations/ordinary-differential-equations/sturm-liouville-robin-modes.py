"""First three eigenfunctions of a Sturm-Liouville problem with a Robin end.

Problem: -y'' = lambda y on 0 <= x <= 1, with y(0) = 0 and y'(1) + h y(1) = 0, h = 1.
The eigenfunctions are sin(k x) with k cos k + h sin k = 0, found here by bisection:
k = 2.029, 4.913, 7.979 (lambda = k^2 = 4.116, 24.14, 63.66). The n-th eigenfunction has n - 1
zeros inside the interval (open markers). Short grey lines at x = 1 show the slope y' = -h y
imposed there by the boundary condition.
Used by content/differential-equations/ordinary-differential-equations/sturm-liouville-problems.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/ordinary-differential-equations/sturm-liouville-robin-modes.py
"""
from math import sin, cos, pi
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
H_ROBIN = 1.0
X0, X1, YT, YB = 70, 520, 30, 250


def g(k):
    return k * cos(k) + H_ROBIN * sin(k)


def root(a, b):
    for _ in range(80):
        m = (a + b) / 2
        if g(a) * g(m) <= 0:
            b = m
        else:
            a = m
    return (a + b) / 2


KS = [root((n - 0.5) * pi + 1e-9, n * pi) for n in (1, 2, 3)]
MODES = [(KS[0], RED, ""), (KS[1], BLUE, "7 4"), (KS[2], GREEN, "2 3")]


def px(x):
    return round(X0 + (X1 - X0) * x)


def py(y):
    return round((YT + YB) / 2 - (YB - YT) / 2 * y / 1.1)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
out.append(f'<path d="M{X0} {YT}V{YB}M{X0} {py(0)}H{X1 + 10}M{X1} {YT}V{YB}" stroke="{INK}" fill="none"/>')
ticks = "".join(f"M{px(x / 4)} {py(0)}v4" for x in range(5)) + "".join(f"M{X0} {py(y)}h-4" for y in (-1, 0, 1))
out.append(f'<path d="{ticks}" stroke="{INK}"/>')
for k, col, dash in MODES:
    pts = " ".join(f"{px(i / 200)},{py(sin(k * i / 200))}" for i in range(201))
    st = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.5"{st}/>')
    # slope at x = 1 from the Robin condition: y' = -h y
    y1 = sin(k)
    dx = 0.06
    a = (px(1 - dx), py(y1 + H_ROBIN * y1 * dx))
    b = (px(1 + dx), py(y1 - H_ROBIN * y1 * dx))
    out.append(f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}" stroke="#888" stroke-width="4" stroke-opacity="0.6"/>')
    out.append(f'<circle cx="{px(1)}" cy="{py(y1)}" r="4" fill="{col}"/>')
    for j in range(1, 4):
        z = j * pi / k
        if z < 1:
            out.append(f'<circle cx="{px(z)}" cy="{py(0)}" r="5" fill="white" stroke="{col}" stroke-width="2"/>')
for x in range(5):
    out.append(f'<text x="{px(x / 4)}" y="{py(0) + 18}" text-anchor="middle">{x / 4:g}</text>')
for y in (-1, 1):
    out.append(f'<text x="{X0 - 8}" y="{py(y) + 4}" text-anchor="end">{str(y).replace("-", "−")}</text>')
out.append(f'<text x="{X1 + 14}" y="{py(0) + 4}">x</text>')
out.append(f'<text transform="translate(28 {(YT + YB) // 2}) rotate(-90)" text-anchor="middle">eigenfunction sin(kₙx)</text>')
out.append(f'<text x="{X1}" y="{YB + 30}" text-anchor="middle">Robin end: y′(1) = −y(1)</text>')
out.append(f'<text x="{X0}" y="{YB + 30}" text-anchor="middle">y(0) = 0</text>')
for i, (k, col, dash) in enumerate(MODES):
    y = 70 + 40 * i
    st = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M548 {y}h28" stroke="{col}" stroke-width="2.5"{st}/>')
    out.append(f'<text x="582" y="{y - 4}">n = {i + 1}</text>')
    out.append(f'<text x="582" y="{y + 12}" font-size="11">λ = {k * k:.2f}</text>')
out.append(f'<text x="548" y="200" font-size="11">○ interior zeros</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
