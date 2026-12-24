"""Index ellipsoid of a biaxial crystal, and its index surface in the plane of the optic axes.

Left: ellipsoid with semi-axes n1 < n2 < n3 (exaggerated: 1.3, 1.6, 2.0), drawn in orthographic
projection, with the section perpendicular to a wave direction s and the two semi-axes of that section.
Right: in the x-z plane, refractive index plotted as distance from the origin along the wave direction.
Used by content/optics/optics-of-media/crystal-optics.md.
"""
import re
from math import atan2, cos, pi, sin, sqrt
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


W, H = 660, 370
N1, N2, N3 = 1.3, 1.6, 2.0                # principal indices along x, y, z
AZ, EL = 0.62, 0.42                       # azimuth and elevation of the viewpoint
VIEW = (cos(EL) * cos(AZ), cos(EL) * sin(AZ), sin(EL))
RIGHT = (-sin(AZ), cos(AZ), 0)
UP = (-sin(EL) * cos(AZ), -sin(EL) * sin(AZ), cos(EL))
CX, CY, SC = 160, 205, 72


def dot(a, b):
    return sum(p * q for p, q in zip(a, b))


def proj(p):
    return CX + SC * dot(p, RIGHT), CY - SC * dot(p, UP)


def section(u, v):
    """Principal semi-axes of the central section of the ellipsoid in the plane of orthonormal u, v."""
    eta = (1 / N1**2, 1 / N2**2, 1 / N3**2)
    q = lambda a, b: sum(e * p * r for e, p, r in zip(eta, a, b))
    t = atan2(2 * q(u, v), q(u, u) - q(v, v)) / 2
    axes = []
    for a in (t, t + pi / 2):
        d = [cos(a) * p + sin(a) * r for p, r in zip(u, v)]
        axes.append([c / sqrt(q(d, d)) for c in d])
    return axes


def ellipse(a, b, color, w, dash=""):
    """Ellipse with semi-axis vectors a, b; the half behind the centre is drawn thin."""
    pts = [[cos(t) * p + sin(t) * q for p, q in zip(a, b)] for t in (i * pi / 24 for i in range(49))]
    line([proj(p) for p in pts], color, w, dash)


def arrow(a, b, color, w=2.0, dash=""):
    line([a, b], color, w, dash)
    head(a, b, color, size=9)


# --- Left: outline, axes, section ---
# points of the outline: directions d in the picture plane, support function of the ellipsoid
outline = []
for i in range(61):
    t = i * pi / 30
    d = [cos(t) * r + sin(t) * u for r, u in zip(RIGHT, UP)]
    g = [N1**2 * d[0], N2**2 * d[1], N3**2 * d[2]]
    outline.append(proj([c / sqrt(dot(d, g)) for c in g]))
line(outline, INK, 1.8, fill=OCHRE, extra=' fill-opacity=".13"')
for ax, n, lab in (((1, 0, 0), N1, "1"), ((0, 1, 0), N2, "2"), ((0, 0, 1), N3, "3")):
    end = proj([n * c for c in ax])
    line([proj((0, 0, 0)), end], INK, 1, "3 3")
    tip = proj([(n + (0.55 if lab != "1" else 0.9)) * c for c in ax])
    arrow(end, tip, INK, 1.2)
    name = {"1": "x", "2": "y", "3": "z"}[lab]
    dx, dy = {"1": (-12, 14), "2": (8, 14), "3": (10, 6)}[lab]
    text(tip[0] + dx, tip[1] + dy, it(name), "start")
th, ph = 0.95, 1.15                       # direction of the wave
s = (sin(th) * cos(ph), sin(th) * sin(ph), cos(th))
u = (-sin(ph), cos(ph), 0)
v = (cos(th) * cos(ph), cos(th) * sin(ph), -sin(th))
a, b = section(u, v)
ellipse(a, b, BLUE, 2)
arrow(proj((0, 0, 0)), proj([2.45 * c for c in s]), INK, 2.4)
q = proj([2.45 * c for c in s])
text(q[0] + 6, q[1] + 2, it("s"), "start")
long, short = (a, b) if dot(a, a) > dot(b, b) else (b, a)
long = [-c for c in long] if dot(long, UP) < 0 else long
short = [-c for c in short] if dot(short, RIGHT) > 0 else short
arrow(proj((0, 0, 0)), proj(long), RED, 2.4)
arrow(proj((0, 0, 0)), proj(short), RED, 2.4, "6 3")
p = proj(long)
text(p[0] - 4, p[1] - 8, f'{it("n")}{sub("b")}', "end", RED)
p = proj(short)
text(p[0] - 6, p[1] + 6, f'{it("n")}{sub("a")}', "end", RED)
text(12, 20, "Index ellipsoid", "start", extra=' font-weight="bold"')

# --- Right: index surface in the x-z plane ---
text(360, 20, "Index against direction, x-z plane", "start", extra=' font-weight="bold"')
CX, CY, SC = 500, 200, 66
P = lambda n, t: (CX + SC * n * sin(t), CY - SC * n * cos(t))
arrow((CX - 145, CY), (CX + 148, CY), INK, 1.1)
arrow((CX, CY + 114), (CX, CY - 155), INK, 1.1)
text(CX + 140, CY + 18, it("x"))
text(CX + 12, CY - 146, it("z"))
ts = [i * pi / 36 for i in range(73)]
line([P(N2, t) for t in ts], BLUE, 2.2, "7 4")
line([P(1 / sqrt(cos(t)**2 / N1**2 + sin(t)**2 / N3**2), t) for t in ts], RED, 2.2)
V = atan2(sqrt(1 / N1**2 - 1 / N2**2), sqrt(1 / N2**2 - 1 / N3**2))
for sgn in (1, -1):
    line([P(2.15, sgn * V), P(-2.15, sgn * V)], GREEN, 1.8, "9 3 2 3")
    for r in (N2, -N2):
        x, y = P(r, sgn * V)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{GREEN}"/>')
x, y = P(2.15, V)
text(x + 4, y - 6, "optic axis", "end", GREEN)
arc = [P(0.6, V * i / 12) for i in range(13)]
line(arc, GREEN, 1.3)
text(CX + 16, CY - 46, it("V"), "start", GREEN)
text(360, 332, "dashed: field along y, index n₂", "start", BLUE)
text(360, 352, "solid: field in the plane, from n₁ to n₃", "start", RED)
save(W, H)
