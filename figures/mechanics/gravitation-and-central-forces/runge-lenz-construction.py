"""The Runge-Lenz vector A along an orbit with e = 0.5.

Left: four positions; the momentum turns, A is the same arrow everywhere.
Right: p x L = A + mk r^ at the same four positions. A is fixed and mk r^ is a radius of a circle,
so the tip of p x L runs round that circle.
Used by content/mechanics/gravitation-and-central-forces/runge-lenz-vector.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/gravitation-and-central-forces/runge-lenz-construction.py
"""
from math import cos, hypot, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 322
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12.5" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s, sub=""):
    """Italic symbol, with an optional subscript (then the last thing in the label)."""
    low = f'<tspan dy="4" font-size="11">{sub}</tspan>' if sub else ""
    return f'<tspan font-style="italic">{s}</tspan>{low}'


def text(x, y, s, color=INK, anchor="start", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none", extra=""):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dashes}{extra}/>')


def poly(pts, close=False):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else "")


def dot(x, y, r=4, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def arrow(x0, y0, x1, y1, color=INK, width=1.8, dash=""):
    """Line from (x0, y0) to (x1, y1) with a filled head at the end."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 8 * ux, y1 - 8 * uy
    path(poly([(x0, y0), (bx, by)]), color, width, dash)
    out.append(f'<path d="{poly([(x1, y1), (bx - 3.5 * uy, by + 3.5 * ux), (bx + 3.5 * uy, by - 3.5 * ux)], True)}" fill="{color}"/>')

e, MK = 0.5, 82                   # eccentricity; length in pixels that stands for mk
POS = [(0, "1"), (80, "2"), (180, "3"), (255, "4")]
# --- Left: orbit ---
a = 122
Fx, Fy = 212, 160
p = a * (1 - e * e)


def orbit(deg):
    r = p / (1 + e * cos(radians(deg)))
    return Fx + r * cos(radians(deg)), Fy - r * sin(radians(deg))


path(poly([orbit(d) for d in range(0, 360, 5)], True), INK, 1.3)
dot(Fx, Fy, 6, OCHRE)
for deg, name in POS:
    x, y = orbit(deg)
    t = radians(deg)
    ux, uy = -sin(t), e + cos(t)     # momentum in units of mk/L (y up)
    arrow(x, y, x + 36 * ux, y - 36 * uy, BLUE, 1.6, "5 2")
    arrow(x, y, x + MK * e, y, RED, 2.4)
    dot(x, y, 4)
for (deg, name), (dx, dy) in zip(POS, [(-11, 5), (-4, 19), (-12, 5), (-3, 18)]):
    x, y = orbit(deg)
    text(x + dx, y + dy, name, INK, "middle")
text(14, 22, "along the orbit")
text(14, 308, f"solid: {it('A')}, the same everywhere", RED)
text(196, 22, f"dashed: momentum {it('p')}", BLUE)

# --- Right: circle ---
Ox, Oy = 460, 160
Cx = Ox + MK * e
path(f"M{Cx - MK:.1f} {Oy}a{MK} {MK} 0 1 0 {2 * MK} 0a{MK} {MK} 0 1 0 {-2 * MK} 0", INK, 1, "2 3")
for deg, name in POS:
    x, y = Cx + MK * cos(radians(deg)), Oy - MK * sin(radians(deg))
    if deg % 180:
        path(poly([(Cx, Oy), (x, y)]), OCHRE, 1.8, "2 3")
        arrow(Ox, Oy, x, y, BLUE, 1.8)
    dot(x, y, 4)
arrow(Ox, Oy, Cx, Oy, RED, 2.8)
dot(Ox, Oy, 3)
text(Cx + MK + 9, Oy + 5, "1")
text(Cx + MK * cos(radians(80)), Oy - MK * sin(radians(80)) - 9, "2", INK, "middle")
text(Cx - MK - 9, Oy + 5, "3", INK, "end")
text(Cx + MK * cos(radians(255)), Oy - MK * sin(radians(255)) + 18, "4", INK, "middle")
text(Cx - 14, Oy + 17, it("A"), RED, "middle")
text(Cx + 13, Oy - 32, f"{it('mk')} r̂", OCHRE)
text(Ox + 14, Oy - 44, f"{it('p')}×{it('L')}", BLUE, "end")
text(380, 22, f"{it('p')}×{it('L')} = {it('A')} + {it('mk')} r̂")
text(Cx, 308, f"the tip of {it('p')}×{it('L')} stays on the circle", INK, "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
