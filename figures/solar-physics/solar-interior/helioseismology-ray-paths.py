"""Paths of 3 mHz sound waves in a cross-section of the Sun, for degrees 2, 20 and 75.

Used by solar-physics/solar-interior/helioseismology. The rays are computed from the refraction law
c / (r sin(psi)) = constant. Sound speed: above 0.713 R the formula of an adiabatic envelope,
c^2 = (2/3) G M (1/r - 1/R); below, a table from a simplified solar model (ideal ionised gas, power-law
opacity, proton-proton heating) integrated for these pages.
"""
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, GREY, PALE

GM, R = 1.327e20, 6.957e8
XT = [0, .05, .1, .15, .2, .25, .3, .35, .4, .45, .5, .55, .6, .65, .713]
CT = [495, 499, 499.3, 483.5, 455.2, 423.3, 392.9, 365.6, 341.3, 319.7, 300.3, 282.7, 266.2, 250, 225.2]


def speed(x):
    outer = np.sqrt(2 / 3 * GM / R * np.maximum(1 / np.maximum(x, .7) - 1, 0))
    return np.where(x > .713, outer, np.interp(x, XT, np.array(CT) * 1e3))


def ray(l, nu=3e-3, n=4000):
    """Half a skip: radius (in R) and angle from the lowest point up to the surface, and that radius."""
    w = 2 * math.pi * nu * R / math.sqrt(l * (l + 1))
    lo, hi = .02, 1.
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if speed(mid) / mid > w else (lo, mid)
    s = (np.arange(n) + .5) / n
    x = hi + (1 - hi) * np.sin(math.pi * s / 2) ** 2
    dx = (1 - hi) * math.pi * np.sin(math.pi * s / 2) * np.cos(math.pi * s / 2) / n
    a = speed(x) / x / w
    th = np.cumsum(a / np.sqrt(np.maximum(1 - a * a, 1e-9)) * dx / x)
    return x, th, hi


d = Diagram(640, 440)
cx, cy, S = 225, 220, 195
d.box(cx - S, cy - S, 2 * S, 2 * S, fill=PALE["ochre"], stroke=INK, lw=2, r=S)
b = .713 * S
d.box(cx - b, cy - b, 2 * b, 2 * b, fill="#ffffff", stroke=GREY, lw=1.5, r=b, dash="6 4")


def pt(x, t):
    return cx + S * x * math.sin(t), cy - S * x * math.cos(t)


rays = []
for l, start, hops, col, dash, lw in [(2, 1.75, 2, RED, None, 2), (20, -1.35, 3, BLUE, "9 4", 2), (75, .05, 4, GREEN, None, 3)]:
    x, th, low = ray(l)
    pts = []
    k = np.r_[np.arange(0, 3999, 260), 3999]
    for h in range(hops):
        mid = start + (2 * h + 1) * th[-1]
        pts += [pt(x[i], mid - th[i]) for i in k[::-1]] + [pt(x[i], mid + th[i]) for i in k]
    rays.append((pts, col, dash, lw))
    print(l, "turns at %.3f R, skip %.1f degrees" % (low, math.degrees(2 * th[-1])))
# rays go above the discs: Diagram draws lines first, so append them to the shapes
for pts, col, dash, lw in rays:
    before = len(d.lines)
    d.line(pts, color=col, lw=lw, dash=dash)
    d.shapes.append(d.lines.pop(before))

lx = 452
d.text(lx, 50, "Waves of frequency 3 mHz", anchor="start", bold=True)
for y, col, dash, lw, a, t in [(88, RED, None, 2, "degree 2", "turns at 0.09 R"), (142, BLUE, "9 4", 2, "degree 20", "turns at 0.48 R"),
                               (196, GREEN, None, 3, "degree 75", "turns at 0.85 R")]:
    d.line([(lx, y), (lx + 36, y)], color=col, lw=lw, dash=dash)
    d.text(lx + 46, y - 1, a, anchor="start", color=col, bold=True)
    d.text(lx + 46, y + 17, t, anchor="start", size=13)
d.line([(lx, 262), (lx + 36, 262)], color=GREY, dash="6 4")
d.text(lx + 46, 261, "base of the", anchor="start", size=13)
d.text(lx + 46, 278, "convection zone", anchor="start", size=13)
d.text(lx + 46, 295, "at 0.713 R", anchor="start", size=13)
d.box(lx, 322, 36, 18, fill=PALE["ochre"])
d.text(lx + 46, 331, "convection zone", anchor="start", size=13)
d.save(__file__)
