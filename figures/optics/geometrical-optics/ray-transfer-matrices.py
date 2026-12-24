"""Ray transfer matrices: the state of a ray, and a ray in a periodic row of lenses.

Top: a ray, described by its height h and slope u, crosses a gap (h changes) and a thin lens (u changes).
Bottom: the same ray sent through a row of equal lenses of focal length f, computed by repeated
multiplication, for a spacing of 0.7 f (stable) and of 4.2 f (unstable).
Used by content/optics/geometrical-optics/ray-transfer-matrices.md.
"""
import re
from math import atan2, cos, sin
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


W, H = 660, 420


def lens(x, ya, yb):
    """Symbol of a thin converging lens: a vertical line with arrowheads at the ends."""
    line([(x, ya), (x, yb)], BLUE, 2)
    head((x, yb), (x, ya), BLUE)
    head((x, ya), (x, yb), BLUE)


# --- Top: one gap, one lens. Heights h in pixels above the axis; slopes in pixels per pixel ---
AX = 165
x0, x1, x2 = 90, 330, 600
h1, u1, f = 40, 0.2, 190
h2 = h1 + u1 * (x1 - x0)          # gap
u2 = u1 - h2 / f                  # lens
h3 = h2 + u2 * (x2 - x1)
line([(30, AX), (640, AX)], INK, 1, "8 3 2 3")
text(640, AX + 17, "axis", "end")
lens(x1, 40, AX + 40)
ray = [(x0, AX - h1), (x1, AX - h2), (x2, AX - h3)]
line(ray, RED, 2.4)
head(ray[0], ray[1], RED, 0.55)
head(ray[1], ray[2], RED, 0.4)
for (x, h, lab) in ((x0, h1, sub("1")), (x1 - 10, h2 - 2, sub("2"))):
    line([(x, AX), (x, AX - h)], INK, 1.2, "3 3")
    text(x - 8, AX - h / 2 + 5, it("h") + lab, "end")
line([(x0, AX - h1), (x0 + 70, AX - h1)], INK, 1, "3 3")
text(x0 + 76, AX - h1 + 5, "slope " + it("u") + sub("1"), "start")
line([(x1, AX - h2), (x1 + 100, AX - h2)], INK, 1, "3 3")
text(x1 + 106, AX - h2 + 5, f'slope {it("u")}{sub("2", " = ")}{it("u")}{sub("1", " − ")}{it("h")}{sub("2", "/")}{it("f")}', "start")
text(56, 22, f'gap of length {it("L")}: only the height changes', "start")
text(372, 22, "thin lens: only the slope changes", "start")
text(210, AX + 24, f'{it("h")}{sub("2", " = ")}{it("h")}{sub("1", " + ")}{it("Lu")}{sub("1")}')

# --- Bottom: periodic row of lenses, drawn with equal spacing in pixels ---
N, X0, DX = 10, 60, 57
for (ratio, y, amp, h, name) in ((0.7, 262, 30, 1.0, "stable"), (4.2, 365, 40, 0.02, "unstable")):
    line([(30, y), (640, y)], INK, 1, "8 3 2 3")
    pts, u = [], 0.0              # heights just at each lens; f = 1, spacing = ratio
    for n in range(N + 1):
        pts.append((X0 + n * DX, y - amp * h))
        u -= h
        h += ratio * u
        if abs(amp * h) > 45:
            break
    for n in range(N + 1):
        line([(X0 + n * DX, y - 36), (X0 + n * DX, y + 36)], BLUE, 1.2)
    line(pts, RED, 2.2)
    text(34, y - 44, f'spacing {ratio:g} {it("f")}: {name}', "start")
save(W, H)
