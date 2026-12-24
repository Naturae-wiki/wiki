"""How multipoles fall off with distance and how they vary with direction.

Left: exact potential on the axis of a point charge, of a pair +q, -q and of a triple +q, -2q, +q
with spacing a, against distance, with the leading multipole term of each (dashed).
Right: angular patterns 1, cos(theta) and P2(cos(theta)) as polar curves; solid positive, dashed negative.
Used by content/electromagnetism/electrostatics-in-vacuum/multipole-expansion.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electrostatics-in-vacuum/multipole-falloff-and-patterns.py
"""
from math import *
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
out = []


def text(x, y, s, anchor="middle", color=INK, size=13, italic=False):
    slant = ' font-style="italic"' if italic else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" font-size="{size}"{slant}>{s}</text>')


def line(points, color=INK, width=1.8, dash="", close=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + close
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>')


def head(x, y, a, color=INK, size=9):
    """Arrowhead with its tip at (x, y), pointing at angle a (pixel axes, y downwards)."""
    bx, by, p, q = x - size * cos(a), y - size * sin(a), 0.4 * size * sin(a), 0.4 * size * cos(a)
    out.append(f'<path d="M{x:.1f} {y:.1f}L{bx - p:.1f} {by + q:.1f}L{bx + p:.1f} {by - q:.1f}z" fill="{color}"/>')


def arrow(x0, y0, x1, y1, color=INK, width=2, size=9):
    a = atan2(y1 - y0, x1 - x0)
    line([(x0, y0), (x1 - 0.8 * size * cos(a), y1 - 0.8 * size * sin(a))], color, width)
    head(x1, y1, a, color, size)


def dot(x, y, r=4, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def axes(x0, y0, x1, y1, xt, yt):
    """Frame from (x0, y0) bottom left to (x1, y1) top right; ticks as (pixel, label)."""
    line([(x0, y1), (x0, y0), (x1, y0)], width=1.2)
    for x, s in xt:
        line([(x, y0), (x, y0 + 4)], width=1.2)
        text(x, y0 + 18, s)
    for y, s in yt:
        line([(x0, y), (x0 - 4, y)], width=1.2)
        text(x0 - 7, y + 4.5, s, "end")


def write(w, h):
    start = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
             'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([start, *out, "</svg>"]) + "\n", encoding="utf-8")


X0, Y0, X1, Y1 = 62, 270, 330, 30
PX, PY = (X1 - X0) / log10(20 / 1.5), (Y0 - Y1) / 4      # r/a from 1.5 to 20, four decades


def px(r):
    return X0 + PX * log10(r / 1.5)


def py(v):
    return Y1 - PY * log10(v)


axes(X0, Y0, X1, Y1, [(px(r), str(r)) for r in (2, 5, 10, 20)],
     [(py(10.0 ** -n), s) for n, s in enumerate(("1", "0.1", "0.01", "10⁻³", "10⁻⁴"))])
text(196, 306, "distance r / a on the axis")
text(X0 - 48, 16, "potential / (q / 4πε₀a)", "start")
# exact potential, leading term
CASES = [(RED, lambda r: 1 / r, lambda r: 1 / r, "charge, 1/r", (7, -10)),
         (BLUE, lambda r: 1 / (r - 0.5) - 1 / (r + 0.5), lambda r: 1 / r**2, "dipole, 1/r²", (7, -12)),
         (GREEN, lambda r: 1 / (r - 1) + 1 / (r + 1) - 2 / r, lambda r: 2 / r**3, "quadrupole, 1/r³", (7, 28))]
rs = [1.5 * (20 / 1.5) ** (i / 30) for i in range(31)]
for color, exact, lead, label, (r, dy) in CASES:
    line([(px(s), py(exact(s))) for s in rs if exact(s) < 1], color, 2.2)
    if color != RED:
        line([(px(s), py(lead(s))) for s in rs], INK, 1.2, "4 3")
    text(px(r) + (10 if dy < 0 else -14), py(exact(r)) + dy, label, "start" if dy < 0 else "end", color)

PATTERNS = [(400, 1, "ℓ = 0", RED, lambda c: 1.0), (490, 1, "ℓ = 1", BLUE, lambda c: c),
            (595, 1, "ℓ = 2", GREEN, lambda c: 1.5 * c * c - 0.5)]
for xc, _, label, color, f in PATTERNS:
    yc, scale = 150, 40 if color == RED else 62
    line([(xc, yc - 84), (xc, yc + 84)], INK, 0.9, "2 3")
    pts = [(2 * pi * i / 72, f(cos(2 * pi * i / 72))) for i in range(73)]
    for sign, dash in ((1, ""), (-1, "4 3")):
        run = []
        for th, v in pts + [(0, None)]:
            if v is not None and sign * v >= -1e-9:
                run.append((xc + scale * abs(v) * sin(th), yc - scale * abs(v) * cos(th)))
            else:
                if len(run) > 1:
                    line(run, color, 2.2, dash)
                run = []
    text(xc, 262, label)
text(400, 151, "+")
text(490, 122, "+")
text(490, 186, "−")
text(595, 122, "+")
text(595, 186, "+")
text(581, 154.5, "−")
text(609, 154.5, "−")
text(400, 282, "monopole")
text(490, 282, "dipole")
text(595, 282, "quadrupole")
text(500, 30, "dependence on direction")
write(660, 316)
