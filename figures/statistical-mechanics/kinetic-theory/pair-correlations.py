"""Two places where the two-particle distribution matters.

Left: relative orbits of a colliding pair, integrated for the repulsive potential
e (d/r)^12 with relative kinetic energy e, entering and leaving a sphere around the partner.
Right: joint positions of two beads, each in a harmonic trap of stiffness k and joined by a spring
of the same stiffness: exact one-standard-deviation contour, random samples, and the contour of
the mean-field (uncorrelated) closure.
Used by content/statistical-mechanics/kinetic-theory/bbgky-hierarchy.md.

Run: python figures/statistical-mechanics/kinetic-theory/pair-correlations.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


class Plot:
    """One pair of axes: maps data to pixels and collects SVG elements."""

    def __init__(self, box, xr, yr):
        self.x0, self.y0, self.x1, self.y1 = box  # left, bottom, right, top in pixels
        self.xr, self.yr = xr, yr
        self.out = [f'<path d="M{self.x0} {self.y1}V{self.y0}H{self.x1}" fill="none" stroke="{INK}"/>']

    def px(self, x):
        return self.x0 + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * (self.x1 - self.x0)

    def py(self, y):
        return self.y0 - (y - self.yr[0]) / (self.yr[1] - self.yr[0]) * (self.y0 - self.y1)

    def text(self, x, y, s, anchor="start", color=INK, extra=""):
        self.out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')

    def ticks(self, xs, ys, xlabel, ylabel):
        for v, s in xs:
            self.out.append(f'<path d="M{self.px(v):.1f} {self.y0}v4" stroke="{INK}"/>')
            self.text(self.px(v), self.y0 + 17, s, "middle")
        for v, s in ys:
            self.out.append(f'<path d="M{self.x0} {self.py(v):.1f}h-4" stroke="{INK}"/>')
            self.text(self.x0 - 7, self.py(v) + 4, s, "end")
        self.text((self.x0 + self.x1) / 2, self.y0 + 36, xlabel, "middle")
        x, y = self.x0 - 38, (self.y0 + self.y1) / 2
        self.out.append(f'<text transform="translate({x} {y:.0f}) rotate(-90)" text-anchor="middle">{ylabel}</text>')

    def line(self, pts, color=INK, dash="", width=2):
        p = " ".join(f"{self.px(x):.1f},{self.py(y):.1f}" for x, y in pts)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.out.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>')

    def key(self, x, y, s, color, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.out.append(f'<path d="M{x} {y}h26" stroke="{color}" stroke-width="2"{d}/>')
        self.text(x + 32, y + 4, s, color=color)


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def save(plots, w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12">')
    body = "\n".join(e for p in plots for e in p.out)
    Path(__file__).with_suffix(".svg").write_text(f"{head}\n{body}\n</svg>\n", encoding="utf-8")



def orbit(b, radius=2.6, dt=0.002):
    """Relative orbit (lengths in d, relative kinetic energy equal to e): points inside radius."""
    def acc(p):
        r2 = p @ p
        return 6 * p / r2**7                     # force 12 e r^-13, with e = mu g^2/2, g = 1
    p, v = np.array([-sqrt(radius**2 - b * b), b]), np.array([1.0, 0.0])
    pts, turn = [p.copy()], 0
    while len(pts) < 2 or p @ p < radius**2:
        v = v + acc(p) * dt / 2
        p = p + v * dt
        v = v + acc(p) * dt / 2
        pts.append(p.copy())
        if p @ v < 0:
            turn = len(pts)
    return pts, turn, v


a = Plot((20, 262, 270, 12), (-3.1, 3.1), (-3.1, 3.1))
a.out = []                                       # a drawing, without axes
CX, CY, U = a.px(0), a.py(0), a.px(1) - a.px(0)
a.out.append(f'<circle cx="{CX:.1f}" cy="{CY:.1f}" r="{2.6 * U:.1f}" fill="none" stroke="{INK}" stroke-dasharray="2 3"/>')
a.out.append(f'<circle cx="{CX:.1f}" cy="{CY:.1f}" r="{U / 2:.1f}" fill="#ddd" stroke="{INK}"/>')
for b0 in (-0.9, -0.45, 0.2, 0.65, 1.3):
    pts, turn, v = orbit(b0)
    a.line([tuple(p) for p in pts[:turn:40]] + [tuple(pts[turn])], RED)
    a.line([tuple(p) for p in pts[turn::40]] + [tuple(pts[-1])], BLUE, "6 4")
    x, y, ux, uy = a.px(pts[-1][0]), a.py(pts[-1][1]), v[0] / np.hypot(*v), -v[1] / np.hypot(*v)
    a.out.append(f'<path d="M{x + 7 * ux:.1f} {y + 7 * uy:.1f}l{-8 * ux - 4 * uy:.1f} {-8 * uy + 4 * ux:.1f}l{8 * uy:.1f} {-8 * ux:.1f}z" fill="{BLUE}"/>')
a.key(14, 284, "before: independent", RED)
a.key(190, 284, "after: correlated", BLUE, "6 4")

# Two beads: kT = 4.114e-21 J, k = 1e-6 N/m; variances along (1, 1) and (1, -1) are kT/k and kT/3k.
S = 1e9 * sqrt(4.114e-21 / 1e-6)
b = Plot((408, 246, 640, 14), (-150, 150), (-150, 150))
b.ticks([(x, str(x).replace("-", "−")) for x in (-100, 0, 100)], [(x, str(x).replace("-", "−")) for x in (-100, 0, 100)],
        "position of bead 1 (nm)", "position of bead 2 (nm)")
rng = np.random.default_rng(5)
for p, q in rng.normal(size=(130, 2)) * [S, S / sqrt(3)]:
    x, y = (p + q) / sqrt(2), (p - q) / sqrt(2)
    if max(abs(x), abs(y)) < 147:
        b.out.append(f'<circle cx="{b.px(x):.0f}" cy="{b.py(y):.0f}" r="1.5" fill="{GREEN}"/>')
ang = [2 * pi * i / 48 for i in range(49)]
b.line([(S * (cos(t) + sin(t) / sqrt(3)) / sqrt(2), S * (cos(t) - sin(t) / sqrt(3)) / sqrt(2)) for t in ang], RED)
b.line([(S / sqrt(2) * cos(t), S / sqrt(2) * sin(t)) for t in ang], INK, "6 4")
b.key(418, 22, "exact", RED)
b.key(490, 238, "mean field", INK, "6 4")
save([a, b], 660, 296)
