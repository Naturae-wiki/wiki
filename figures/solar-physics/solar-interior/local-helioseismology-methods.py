"""Three methods of local helioseismology. Left top: computed ray paths (cycloids) between two points of a
plane adiabatic layer, with a horizontal flow. Left bottom: a ring in the plane of horizontal wave numbers,
displaced by a flow (shift exaggerated about 100 times). Right: computed two-skip rays from a region on the
far side to the visible hemisphere.

Used by solar-physics/solar-interior/local-helioseismology. Sound speed as in helioseismology-ray-paths.py:
c^2 = (2/3) G M (1/r - 1/R) above 0.713 R, a table from a simplified solar model below.
"""
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

GM, R = 1.327e20, 6.957e8
XT = [0, .05, .1, .15, .2, .25, .3, .35, .4, .45, .5, .55, .6, .65, .713]
CT = [495, 499, 499.3, 483.5, 455.2, 423.3, 392.9, 365.6, 341.3, 319.7, 300.3, 282.7, 266.2, 250, 225.2]


def speed(x):
    outer = np.sqrt(2 / 3 * GM / R * np.maximum(1 / np.maximum(x, .7) - 1, 0))
    return np.where(x > .713, outer, np.interp(x, XT, np.array(CT) * 1e3))


def half_ray(low, n=4000):
    """From the turning radius low (in R) to the surface: radii, angles, travel time in s."""
    w = speed(low) / low
    s = (np.arange(n) + .5) / n
    x = low + (1 - low) * np.sin(math.pi * s / 2) ** 2
    dx = (1 - low) * math.pi * np.sin(math.pi * s / 2) * np.cos(math.pi * s / 2) / n
    a = speed(x) / x / w
    u = 1 / np.sqrt(np.maximum(1 - a * a, 1e-9))
    return x, np.cumsum(a * u * dx / x), np.sum(u * dx / speed(x)) * R


def ray_with_skip(deg):
    lo, hi = .02, .99
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if math.degrees(2 * half_ray(mid)[1][-1]) > deg else (lo, mid)
    return half_ray(lo)


d = Diagram(740, 400)
# --- time-distance: 30 Mm = 260 px
d.text(20, 18, "1  Time and distance", anchor="start", bold=True)
ax, y0, px = 45, 62, 260 / 30
d.box(20, y0, 320, 112, fill=PALE["ochre"], stroke="none", lw=0)
d.line([(20, y0), (340, y0)], lw=2)
d.shapes.append(d.lines.pop())
for D, col, dash in [(30, RED, None), (15, BLUE, "7 4")]:
    zt, q = D / math.pi, np.linspace(0, math.pi, 25)
    pts = [(ax + px * zt * (p - math.sin(2 * p) / 2), y0 + px * zt * math.sin(p) ** 2) for p in q]
    d.line(pts, color=col, dash=dash, lw=2)
    d.shapes.append(d.lines.pop())
d.node(ax, y0, r=4, fill=INK)
d.node(ax + 260, y0, r=4, fill=INK)
d.text(ax, y0 - 16, "A")
d.text(ax + 260, y0 - 16, "B")
d.text(ax + 130, y0 - 16, "30 000 km", size=13)
d.text(ax + 65, y0 + 14, "15 000 km", size=12, color=BLUE)
for yy in (y0 + 56,):
    d.line([(ax + 105, yy), (ax + 185, yy)], color=INK, lw=2.5, arrow=True)
    d.shapes[-1:] = [d.lines.pop(), d.shapes[-1]]
d.text(ax + 82, yy, "flow", size=13)
d.text(332, y0 + 98, "depth 9500 km", size=12, anchor="end", color=RED)

# --- ring diagram
d.text(20, 208, "2  Rings", anchor="start", bold=True)
cx, cy = 120, 312
d.line([(28, cy), (222, cy)], arrow=True)
d.line([(cx, 392), (cx, 222)], arrow=True)
d.text(232, cy, "kx", size=13, italic=True)
d.text(cx - 16, 228, "ky", size=13, italic=True)
for r in (38, 62):
    d.shapes.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GREY}" stroke-width="1.5" stroke-dasharray="4 4"/>')
    d.shapes.append(f'<circle cx="{cx - r * r * .2 / 62:.1f}" cy="{cy}" r="{r}" fill="none" stroke="{RED}" stroke-width="2"/>')
d.line([(246, 254), (276, 254)], color=GREY, dash="4 4")
d.text(284, 254, "gas at rest", size=12, anchor="start")
d.line([(246, 278), (276, 278)], color=RED, lw=2)
d.text(284, 278, "flow", size=12, anchor="start")
d.text(284, 294, "towards +x", size=12, anchor="start")

# --- far side
d.text(400, 18, "3  The far side", anchor="start", bold=True)
cx, cy, S = 555, 215, 140


def pt(x, deg):
    return cx + S * x * math.cos(math.radians(deg)), cy - S * x * math.sin(math.radians(deg))


d.shapes.append(f'<path d="M{cx} {cy - S} A{S} {S} 0 0 1 {cx} {cy + S} Z" fill="{PALE["grey"]}"/>')
d.shapes.append(f'<circle cx="{cx}" cy="{cy}" r="{S}" fill="none" stroke="{INK}" stroke-width="2"/>')
b = .713 * S
d.shapes.append(f'<circle cx="{cx}" cy="{cy}" r="{b:.1f}" fill="none" stroke="{GREY}" stroke-width="1.5" stroke-dasharray="5 4"/>')
for skip, col, dash in [(60, BLUE, "7 4"), (80, RED, None)]:
    x, th, t = ray_with_skip(skip)
    th = np.degrees(th)
    print("skip", skip, "turns at", round(float(x[0]), 3), "two skips take", round(4 * t / 60), "min")
    k = np.r_[np.arange(0, 3999, 300), 3999]
    for sg in (1, -1):
        pts = []
        for h in (0, 1):
            mid = (h + .5) * skip
            pts += [pt(x[i], sg * (mid - th[i])) for i in k[::-1]] + [pt(x[i], sg * (mid + th[i])) for i in k]
        d.line(pts, color=col, dash=dash, lw=2)
        d.shapes.append(d.lines.pop())
        d.node(*pt(1, sg * 2 * skip), r=4, fill=col, stroke=col)
d.node(cx + S, cy, r=8, fill=OCHRE, lw=2)
d.text(cx + 75, 374, "far side", size=13)
d.text(cx - 75, 374, "visible side", size=13)
d.text(cx + S - 8, 40, "hidden", size=13)
d.text(cx + S - 8, 56, "active region", size=13)
d.line([(cx + S + 2, 72), (cx + S + 2, cy - 14)], arrow=True)
d.text(cx - 80, 46, "waves", size=13)
d.text(cx - 80, 62, "observed here", size=13)
d.line([(cx - 95, 74), (pt(1, 120)[0] - 5, pt(1, 120)[1] - 6)], arrow=True)
d.line([(402, cy), (372, cy)], arrow=True)
d.text(387, cy - 16, "Earth", size=13)
d.save(__file__)
