"""Free-electron metal: field at the surface below and above the plasma frequency, and reflectance.

Left: electric field of light falling from the left on a loss-free free-electron metal at 0.7 and 1.3
times the plasma frequency, at two instants a quarter of a period apart. Right: reflectance at normal
incidence for damping 0.01 w_p, without and with bound electrons (background permittivity 5).
Used by content/optics/optics-of-media/optics-of-metals.md.
"""
import re
from cmath import exp as cexp, sqrt as csqrt
from math import atan2, cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s, after=""):
    """Subscript, followed by text back on the baseline."""
    return f'<tspan dy="4" font-size="10">{s}</tspan>' + (f'<tspan dy="-4">{after}</tspan>' if after else "")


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


W, H = 660, 350


def phase_of(z):
    return atan2(z.imag, z.real)


def index(w, gamma=0.0, eb=1.0):
    """Complex refractive index of a free-electron metal, w and gamma in units of the plasma frequency."""
    n = csqrt(eb - 1 / (w * w + 1j * gamma * w))
    return n if n.imag >= 0 else -n


# --- Left: field against depth. Lengths in units of c / w_p ---
XS, SX = 170, 11.5                        # pixel of the surface, pixels per unit length
for w, y0, name in ((0.7, 110, "0.7"), (1.3, 262, "1.3")):
    out.append(f'<rect x="{XS}" y="{y0 - 58}" width="140" height="116" fill="{OCHRE}" fill-opacity=".18"/>')
    line([(24, y0), (310, y0)], INK, 1)
    n = index(w)
    r = (1 - n) / (1 + n)
    for phase, dash, col in ((0.0, "", BLUE), (pi / 2, "5 4", RED)):
        # shift the time so that, below w_p, one snapshot is at the maximum of the standing wave
        ph = cexp(-1j * (phase + phase_of(1 + r)))
        pts = []
        for px in range(24, 311, 3):
            z = (px - XS) / SX
            f = cexp(1j * w * z) + r * cexp(-1j * w * z) if z < 0 else (1 + r) * cexp(1j * n * w * z)
            pts.append((px, y0 - 25 * (f * ph).real))
        line(pts, col, 2, dash)
    text(24, y0 - 64, f'{it("ω")} = {name} {it("ω")}{sub("p")}', "start")
text(XS + 70, 28, "metal")
text(XS - 60, 28, "vacuum")
text(XS - 8, 340, "depth", "end")
line([(XS, 335), (XS + 60, 335)], INK, 1.2)
head((XS, 335), (XS + 60, 335))

# --- Right: reflectance ---
X = lambda w: 390 + 250 * w / 1.5
Y = lambda f: 290 - 240 * f
line([(X(0), Y(1.03)), (X(0), Y(0)), (X(1.5), Y(0))])
for i in range(4):
    line([(X(i / 2), Y(0)), (X(i / 2), Y(0) + 4)])
    text(X(i / 2), Y(0) + 19, f"{i / 2:g}")
for i in range(6):
    line([(X(0) - 4, Y(i / 5)), (X(0), Y(i / 5))])
    text(X(0) - 8, Y(i / 5) + 4.5, f"{i / 5:g}", "end")
for eb, col, dash in ((1, BLUE, ""), (5, RED, "7 4")):
    ws = sorted({i / 60 for i in range(1, 91)} | {0.004, 0.44, 0.45, 0.455, 0.46, 0.47, 0.49, 0.99, 1.0, 1.01, 1.02})
    refl = [abs((n - 1) / (n + 1)) ** 2 for n in (index(w, 0.01, eb) for w in ws)]
    line([(X(w), Y(f)) for w, f in zip(ws, refl)], col, 2.2, dash)
text(X(0), 24, "reflectance", "middle")
for i, s in enumerate(("free", "electrons", "only")):
    text(X(1.06), Y(0.8) + 17 * i, s, "start", BLUE)
for i, s in enumerate(("with bound", "electrons")):
    text(X(0.51), Y(0.34) + 17 * i, s, "start", RED)
text(X(0.75), 336, f'frequency, {it("ω")} / {it("ω")}{sub("p")}')
save(W, H)
