"""Guided light in a symmetric slab: rays, transverse field of the modes, and effective index.

Left: a guided ray and one that leaks, in a slab with core index 1.50 and cladding index 1.45, and the
three TE modes of a slab 3 wavelengths thick (angles in the ray sketch exaggerated).
Right: normalized effective index of the first four TE modes against the parameter V.
Used by content/optics/fibers-and-photonics/dielectric-waveguides.md.
"""
import re
from math import atan2, cos, exp, pi, sin, sqrt, tan
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def line(pts, color=INK, w=1.6, dash="", fill="none", extra=""):
    """Polyline through pts, in pixels."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    out.append(f'<polyline points="{p}" fill="{fill}" stroke="{color}" stroke-width="{w}"{d}{extra}/>')


def text(x, y, s, anchor="middle", color=INK, extra=""):
    if "<tspan" in s and anchor != "start":     # place by estimated width: some renderers misplace tspans
        width = 7.7 * len(re.sub("<[^>]*>", "", s))
        x, anchor = x - width / (2 if anchor == "middle" else 1), "start"
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def head(a, b, color=INK, t=1.0, size=8):
    """Arrowhead on the segment a-b with its tip at the fraction t of the way."""
    x, y = a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])
    g = atan2(b[1] - a[1], b[0] - a[0])
    q = [(x, y)] + [(x - size * cos(g + e), y - size * sin(g + e)) for e in (0.42, -0.42)]
    out.append('<polygon points="' + " ".join(f"{u:.1f},{v:.1f}" for u, v in q) + f'" fill="{color}"/>')


def save(width, height):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" '
           f'height="{height}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" '
           f'stroke-linejoin="round">\n' + "\n".join(out) + "\n</svg>\n")
    Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")


W, H = 660, 352


def solve(V, m):
    """Transverse phase u = kappa a of mode m (None below cutoff), by bisection."""
    if V <= m * pi / 2:
        return None
    lo, hi = m * pi / 2 + 1e-9, min(V, (m + 1) * pi / 2) - 1e-9
    for _ in range(60):
        u = (lo + hi) / 2
        left = u * tan(u) if m % 2 == 0 else -u / tan(u)
        lo, hi = (lo, u) if left > sqrt(max(V * V - u * u, 0)) else (u, hi)
    return lo


# --- Left, top: rays ---
XA, XB, YT, YB = 14, 312, 48, 98
out.append(f'<rect x="{XA}" y="{YT}" width="{XB - XA}" height="{YB - YT}" fill="{BLUE}" fill-opacity=".14"/>')
line([(XA, YT), (XB, YT)], INK, 1.2)
line([(XA, YB), (XB, YB)], INK, 1.2)
ray = [(XA, 73), (64, YT), (164, YB), (264, YT), (XB, 72)]
line(ray, BLUE, 2)
for i in (1, 2):
    head(ray[i], ray[i + 1], BLUE, 0.3)
leak = [(150, 73), (175, YT), (207, 20)]
line(leak, RED, 2, "6 4")
head(leak[1], leak[2], RED)
line([(64, 32), (64, 72)], INK, 1, "3 3")
arc = [(64 + 20 * sin(t), YT + 20 * cos(t)) for t in (1.107 * i / 8 for i in range(9))]
line(arc, INK, 1)
text(70, 86, it("θ"), "start")
text(216, 30, "too steep: leaks", "start", RED)
text(XA, 116, "core between two layers of cladding", "start")

# --- Left, bottom: mode profiles, V for a slab 3 wavelengths thick ---
V = pi * 3 * sqrt(1.50**2 - 1.45**2)
SX = 25                                   # pixels per half thickness
for m, col, dash in ((0, BLUE, ""), (1, RED, "7 4"), (2, GREEN, "2 3")):
    cx, y0 = 62 + 102 * m, 270
    out.append(f'<rect x="{cx - SX}" y="190" width="{2 * SX}" height="118" fill="{BLUE}" fill-opacity=".14"/>')
    line([(cx - 48, y0 - 20), (cx + 48, y0 - 20)], INK, 1)
    u = solve(V, m)
    g = sqrt(V * V - u * u)
    f = cos if m % 2 == 0 else sin
    pts = []
    for i in range(-48, 49, 2):
        x = i / SX
        if abs(x) <= 1:
            v = f(u * x)
        else:
            v = f(u) * exp(-g * (abs(x) - 1)) * (1 if x > 0 or m % 2 == 0 else -1)
        pts.append((cx + i, y0 - 20 - 42 * v))
    line(pts, col, 2.2, dash)
    text(cx, 326, f'{it("m")} = {m}', color=col)
text(14, 160, "field across the slab, thickness 3λ", "start")
text(14, 178, "(shaded: core)", "start")

# --- Right: b(V) ---
X = lambda v: 390 + 250 * v / 7
Y = lambda b: 300 - 245 * b
line([(X(0), Y(1.03)), (X(0), Y(0)), (X(7), Y(0))])
for v in range(0, 8):
    line([(X(v), Y(0)), (X(v), Y(0) + 4)])
    text(X(v), Y(0) + 19, str(v))
for i in range(0, 6):
    line([(X(0) - 4, Y(i / 5)), (X(0), Y(i / 5))])
    text(X(0) - 8, Y(i / 5) + 4.5, f"{i / 5:g}", "end")
for m, col, dash in ((0, BLUE, ""), (1, RED, "7 4"), (2, GREEN, "2 3"), (3, OCHRE, "9 3 2 3")):
    v0 = m * pi / 2
    pts = [(X(v0), Y(0))]
    for i in range(1, 41):
        v = v0 + (7 - v0) * i / 40
        pts.append((X(v), Y(1 - (solve(v, m) / v) ** 2)))
    line(pts, col, 2.2, dash)
line([(X(V), Y(0)), (X(V), Y(1))], INK, 1, "3 3")
text(X(V), Y(1) - 6, "slab on the left")
for m, (v, b) in enumerate(((1.75, 0.6), (3.35, 0.4), (4.85, 0.3), (5.9, 0.13))):
    text(X(v), Y(b), str(m), color=(BLUE, RED, GREEN, OCHRE)[m], extra=' font-weight="bold"')
text(340, 24, "normalized index of the mode, " + it("b"), "start")
text(X(3.5), 343, f'parameter {it("V")} = π{it("d")} NA / λ')
save(W, H)
