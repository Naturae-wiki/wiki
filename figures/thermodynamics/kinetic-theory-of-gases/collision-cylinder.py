"""The collision cylinder: a molecule hits every other one whose centre lies within a distance d.

A disc of diameter d moves among fixed discs of the same size and bounces off them elastically
(two-dimensional model, computed by following each straight flight to the first contact).
Used by content/thermodynamics/kinetic-theory-of-gases/mean-free-path-of-gas-molecules.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/kinetic-theory-of-gases/collision-cylinder.py
"""
from math import atan2, cos, hypot, sin, sqrt
from pathlib import Path
from random import Random

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 320
DIAM = 34.0                             # molecular diameter in pixels
TOP, BOTTOM = 12, 268                   # drawing area
SEED, COUNT = 143410, 14                # chosen so that the path shows a few collisions


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


def path(d, color=INK, width=1.0, dash="", extra=""):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{dashes}{extra}/>'


def line(points, *style):
    """Polyline through pixel points, with the style arguments of path()."""
    return path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), *style)


def arrow(x0, y0, x1, y1, color=INK, width=1.6, head=7):
    """Straight arrow from (x0, y0) to (x1, y1)."""
    a = atan2(y1 - y0, x1 - x0)
    p, q = ((x1 - head * cos(a + s), y1 - head * sin(a + s)) for s in (0.42, -0.42))
    xb, yb = x1 - 0.8 * head * cos(a), y1 - 0.8 * head * sin(a)
    return (line([(x0, y0), (xb, yb)], color, width)
            + f'<polygon points="{x1:.1f},{y1:.1f} {p[0]:.1f},{p[1]:.1f} {q[0]:.1f},{q[1]:.1f}" fill="{color}"/>')


out = []

def scatterers(seed):
    """COUNT fixed discs at random, not overlapping each other or the starting point."""
    rng, discs = Random(seed), []
    while len(discs) < COUNT:
        c = rng.uniform(20, W - 20), rng.uniform(TOP + 20, BOTTOM - 20)
        if all(hypot(c[0] - a, c[1] - b) > 1.25 * DIAM for a, b in discs) and c[0] > 90:
            discs.append(c)
    return discs


def flight(p, u, discs):
    """Distance to the first contact (centres DIAM apart) along the unit vector u, and the disc hit."""
    best = (float("inf"), None)
    for c in discs:
        rx, ry = c[0] - p[0], c[1] - p[1]
        along, miss2 = rx * u[0] + ry * u[1], (rx * u[1] - ry * u[0]) ** 2
        if along > 0 and miss2 < DIAM**2:
            s = along - sqrt(DIAM**2 - miss2)
            if 1e-6 < s < best[0]:
                best = (s, c)
    return best


def trace(discs):
    """Path of the moving centre until it leaves the drawing, and the discs it hits."""
    p, u, route, struck = (30.0, 150.0), (1.0, 0.0), [(30.0, 150.0)], []
    while True:
        s, c = flight(p, u, discs)
        if c is None:
            s = 700
        p = (p[0] + s * u[0], p[1] + s * u[1])
        route.append(p)
        if c is None or not (0 < p[0] < W and TOP < p[1] < BOTTOM):
            return route, struck
        nx, ny = (p[0] - c[0]) / DIAM, (p[1] - c[1]) / DIAM      # line of centres
        k = 2 * (u[0] * nx + u[1] * ny)
        u = (u[0] - k * nx, u[1] - k * ny)
        struck.append(c)


discs = scatterers(SEED)
route, struck = trace(discs)
out.append(f'<clipPath id="a"><rect x="0" y="{TOP}" width="{W}" height="{BOTTOM - TOP}"/></clipPath><g clip-path="url(#a)">')
out.append(line(route, "#EBDCC3", 2 * DIAM, "", ' stroke-linejoin="round"'))                      # corridor of half-width d
for c in discs:
    hit = c in struck
    out.append(f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{DIAM / 2:.0f}" fill="{"#D9A79E" if hit else "#fff"}" '
               f'stroke="{RED if hit else INK}" stroke-width="{2.4 if hit else 1.2}"/>')
    out.append(f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="2" fill="{INK}"/>')
out.append(line(route, BLUE, 2.2))
for p in route[1:-1]:
    out.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{DIAM / 2:.0f}" fill="none" stroke="{BLUE}" stroke-width="1.3" stroke-dasharray="3 3"/>')
x, y = route[0]
out.append(f'<circle cx="{x}" cy="{y}" r="{DIAM / 2:.0f}" fill="{BLUE}" fill-opacity="0.45" stroke="{BLUE}" stroke-width="2"/></g>')
xw = 74
out.append(arrow(xw, y, xw, y - DIAM, OCHRE, 1.6, 6) + arrow(xw, y, xw, y + DIAM, OCHRE, 1.6, 6))
out.append(text(xw + 6, y - 12, it("d"), "start", OCHRE) + text(xw + 6, y + 22, it("d"), "start", OCHRE))
# --- Key ---
ky = 294
out.append(f'<circle cx="24" cy="{ky}" r="9" fill="{BLUE}" fill-opacity="0.45" stroke="{BLUE}" stroke-width="2"/>')
out.append(text(38, ky + 4, "moving molecule"))
out.append(f'<circle cx="172" cy="{ky}" r="9" fill="#D9A79E" stroke="{RED}" stroke-width="2.4"/>')
out.append(text(186, ky + 4, "hit: centre within the band"))
out.append(f'<circle cx="388" cy="{ky}" r="9" fill="#fff" stroke="{INK}" stroke-width="1.2"/>')
out.append(text(402, ky + 4, "missed"))
out.append(f'<rect x="476" y="{ky - 9}" width="26" height="18" fill="#EBDCC3"/>')
out.append(text(508, ky + 4, f'band of width 2{it("d")}'))

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12">\n' + "\n".join(out) + "\n</svg>\n")
Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")
