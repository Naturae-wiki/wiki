"""Pitch-angle scattering of an electron beam by fixed ions.

Left: distribution of xi = cos(theta) at four times, from the exact solution of
df/dt = (nu/2) d/dxi [(1 - xi^2) df/dxi] for a perfect initial beam: Legendre series with
coefficients decaying as exp(-l(l+1) nu t/2). Right: mean of xi and of (3 xi^2 - 1)/2 against
time, with the averages over random walks of 20000 electrons on the sphere (markers).
Used by content/plasma-physics/kinetic-theory-of-plasmas/fokker-planck-collision-operator.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import exp, pi
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 330


def dist(xi, s):
    """f(xi), normalised to 1 on (-1, 1), a time s after a perfect beam."""
    p0, p1, total = 1.0, xi, 0.5
    for n in range(1, 80):
        total += (2 * n + 1) / 2 * exp(-n * (n + 1) * s / 2) * p1
        p0, p1 = p1, ((2 * n + 1) * xi * p1 - n * p0) / (n + 1)
    return total


def walk(times, n=20000, dt=0.005):
    """Random walk of unit vectors with <d theta^2> = 2 nu dt; returns the two averages."""
    rng = np.random.default_rng(1)
    v = np.tile([0.0, 0.0, 1.0], (n, 1))
    out, t = [], 0.0
    for goal in times:
        while t < goal - 1e-9:
            kick = rng.normal(0, dt ** 0.5, (n, 3))
            v += kick - (kick * v).sum(1)[:, None] * v
            v /= np.linalg.norm(v, axis=1)[:, None]
            t += dt
        out.append((v[:, 2].mean(), (1.5 * v[:, 2] ** 2 - 0.5).mean()))
    return out


def text(x, y, s, anchor="middle", color=INK, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


def frame(x0, x1, y0, y1, xt, yt, px, py):
    s = f'<path d="M{x0} {y1}V{y0}H{x1}" fill="none" stroke="{INK}"/>'
    for v in xt:
        s += f'<path d="M{px(v):.1f} {y0}v4" stroke="{INK}"/>' + text(px(v), y0 + 18, f"{v:g}".replace("-", "−"))
    for v in yt:
        s += f'<path d="M{x0} {py(v):.1f}h-4" stroke="{INK}"/>' + text(x0 - 8, py(v) + 5, f"{v:g}", "end")
    return s


def poly(pts, color, dash):
    return ('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
            + f'" fill="none" stroke="{color}" stroke-width="2.3" stroke-dasharray="{dash}"/>')


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
Y0, Y1 = 275, 35


def ax(x):
    return 55 + (x + 1) / 2 * 260


def ay(f):
    return Y0 - f / 4 * (Y0 - Y1)


o.append(f'<clipPath id="c"><path d="M55 {Y1}h262v{Y0 - Y1}h-262z"/></clipPath>')
o.append(frame(55, 315, Y0, Y1, (-1, -0.5, 0, 0.5, 1), range(5), ax, ay) + '<g clip-path="url(#c)">')
for s, color, dash in ((0.1, INK, "none"), (0.3, RED, "8 4"), (1, BLUE, "2 4"), (3, GREEN, "10 3 2 3")):
    o.append(poly([(ax(i / 30 - 1), ay(dist(i / 30 - 1, s))) for i in range(61)], color, dash))
o.append("</g>")
for i, (s, color, dash) in enumerate(((0.1, INK, "none"), (0.3, RED, "8 4"), (1, BLUE, "2 4"), (3, GREEN, "10 3 2 3"))):
    y = 60 + 22 * i
    o.append(poly([(75, y), (111, y)], color, dash) + text(119, y + 5, f"νt = {s:g}", "start", color))
o.append(text(185, 315, "cos θ (1 = original direction)"))
o.append(text(0, 0, "distribution", extra=' transform="translate(20 155) rotate(-90)"'))


def bx(t):
    return 405 + t / 3 * 235


def by(v):
    return Y0 - v * (Y0 - Y1)


o.append(frame(405, 640, Y0, Y1, (0, 1, 2, 3), (0, 0.5, 1), bx, by))
o.append(poly([(bx(i / 20), by(exp(-i / 20))) for i in range(61)], RED, "none"))
o.append(poly([(bx(i / 20), by(exp(-3 * i / 20))) for i in range(61)], BLUE, "8 4"))
times = [0.1, 0.2, 0.4, 0.7, 1, 1.5, 2, 2.6]
means = walk(times)
for t, (a, b) in zip(times, means):
    o.append(f'<circle cx="{bx(t):.1f}" cy="{by(a):.1f}" r="4.5" fill="none" stroke="{RED}" stroke-width="1.7"/>')
    o.append(f'<path d="M{bx(t) - 4:.1f} {by(b) - 4:.1f}l8 8m0 -8l-8 8" stroke="{BLUE}" stroke-width="1.7"/>')
for i, (line, color) in enumerate((("circles: mean of cos θ,", RED), ("line exp(−νt)", RED),
                                   ("crosses: mean of", BLUE), ("(3 cos²θ − 1)/2,", BLUE),
                                   ("line exp(−3νt)", BLUE))):
    o.append(text(482, 48 + 19 * i + 8 * (i > 1), line, "start", color))
o.append(text(522, 315, "time, νt"))
o.append(text(0, 0, "average", extra=' transform="translate(365 155) rotate(-90)"'))
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
if __name__ == "__main__":
    print([(t, round(a, 3), round(exp(-t), 3), round(b, 3), round(exp(-3 * t), 3)) for t, (a, b) in zip(times, means)])
