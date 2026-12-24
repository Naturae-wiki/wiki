"""Aberrations of a spherical mirror and typical blur patterns.

Top left: parallel rays reflected by a concave spherical mirror (R = 200 mm), traced with the exact law
of reflection. Top right: the same rays near the focus, magnified. Bottom: blur patterns computed from
the third-order wavefront errors: each closed curve is one ring of the aperture.
Used by content/optics/geometrical-optics/optical-aberrations.md.
"""
from math import asin, atan2, cos, pi, sin, sqrt, tan
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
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


W, H = 660, 500
R = 200.0


def reflected(h):
    """Axis crossing (distance from the vertex), slope and mirror point of the ray at height h."""
    a = asin(h / R)
    return R - R / (2 * cos(a)), tan(2 * a), R - R * cos(a)


# --- Top left: whole mirror; the light arrives from the left. ---
S, XV, YA = 1.62, 252, 150
X = lambda x: XV - S * x
Y = lambda y: YA - S * y
line([(8, YA), (XV + 8, YA)], w=0.8)
for h in range(-80, 81, 20):
    if not h:
        continue
    x0, m, xm = reflected(h)
    c, d = (RED, "7 4") if abs(h) == 80 else (BLUE, "")
    end = 118.0 if abs(h) == 80 else 135.0
    line([(8, Y(h)), (X(xm), Y(h)), (X(end), Y(h - m * (end - xm)))], c, 1.4, d)
    head((8, Y(h)), (X(xm), Y(h)), c, 0.3, 7)
line([(X(reflected(h)[2]), Y(h)) for h in range(-88, 89, 8)], w=4)
bx = (X(104), Y(8), S * 20, S * 16)
out.append(f'<rect x="{bx[0]:.1f}" y="{bx[1]:.1f}" width="{bx[2]:.1f}" height="{bx[3]:.1f}" fill="none" stroke="{INK}"/>')
# --- Top right: the focal region, x from 104 to 84 mm, y within 8 mm. ---
K, X0, Y0 = 17.5, 300, 150
U = lambda x: X0 + K * (104 - x)
V = lambda y: Y0 - K * y
line([(bx[0] + bx[2], bx[1]), (X0, V(8))], w=0.7, dash="2 3")
line([(bx[0] + bx[2], bx[1] + bx[3]), (X0, V(-8))], w=0.7, dash="2 3")
out.append(f'<rect x="{X0}" y="{V(8):.1f}" width="{20 * K:.0f}" height="{16 * K:.0f}" fill="#fff" fill-opacity=".6" stroke="{INK}"/>')
line([(X0, Y0), (X0 + 20 * K, Y0)], w=0.8)
for h in range(-80, 81, 10):
    if not h:
        continue
    x0, m, _ = reflected(h)
    pts = []
    for x in (84.0, 104.0):
        y = -m * (x - x0)
        if abs(y) > 8:
            x = x0 - (8 if y > 0 else -8) / m
            y = 8 if y > 0 else -8
        pts.append((U(x), V(y)))
    line(pts, *((RED, 1.6, "7 4") if abs(h) == 80 else (BLUE, 1.0, "")))
for x, c, s, dy in ((100.0, BLUE, "paraxial focus", 1), (reflected(80)[0], RED, "marginal focus", 1)):
    out.append(f'<circle cx="{U(x):.1f}" cy="{Y0}" r="4.5" fill="{c}"/>')
    px = U(x) + (16 if c == BLUE else 14)
    line([(U(x), Y0 + 5), (U(x), 270)], c, 1, "2 3")
    out.append(f'<rect x="{px - 66:.0f}" y="268" width="108" height="19" fill="#fff"/>')
    text(px - 12, 282, s, color=c)

# --- Bottom: blur patterns. e(px, py) is the ray displacement for the aperture point (px, py). ---
text(W / 2, 326, "Blur of a point, ring by ring of the aperture")


def spot(cx, cy, e, scale, turns=2, zones=(0.25, 0.5, 0.75, 1.0)):
    for i, z in enumerate(zones):
        pts = []
        for j in range(25):
            a = turns * pi * j / 24
            ex, ey = e(z * sin(a), z * cos(a))
            pts.append((cx + scale * ex, cy - scale * ey))
        line(pts, RED if z == zones[-1] else BLUE, 1.4, "5 3" if z == zones[-1] else "")


spot(82, 402, lambda x, y: ((x * x + y * y) * x, (x * x + y * y) * y), 38)
spot(228, 448, lambda x, y: (2 * x * y, x * x + 3 * y * y), 27, turns=1)
for k, q in enumerate((0.0, 0.5, 1.0)):
    spot(322 + 62 * k, 402, lambda x, y: ((1 - q) * x, q * y), 26)
g = lambda u, v, k: (578 + 34 * u * (1 - k * (u * u + v * v)), 402 - 34 * v * (1 - k * (u * u + v * v)))
for i in range(-2, 3):
    t = [j / 3 - 1 for j in range(7)]
    for pts in ([g(i / 2, u, 0) for u in (-1, 1)], [g(u, i / 2, 0) for u in (-1, 1)]):
        line([(578 + 1.35 * (a - 578), 402 + 1.35 * (b - 402)) for a, b in pts], INK, 0.7, "2 3")
    for pts in ([g(i / 2, u, 0.11) for u in t], [g(u, i / 2, 0.11) for u in t]):
        line([(578 + 1.35 * (a - 578), 402 + 1.35 * (b - 402)) for a, b in pts], BLUE, 1.6)
for x, s in ((82, "spherical"), (228, "coma"), (384, "astigmatism, three focus settings"), (578, "")):
    text(x, 482, s)
text(578, 482, "barrel distortion")
save(W, H)
