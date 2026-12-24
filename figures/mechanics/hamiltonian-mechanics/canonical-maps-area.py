"""What five maps (q, p) -> (Q, P) do to a unit cell of phase space marked with the letter F.

The canonical ones keep both the area and the sense of rotation, {Q, P} = 1; the last two do not.
Used by content/mechanics/hamiltonian-mechanics/canonical-transformations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 430
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def line(points, color=INK, width=1.5, dash="", fill="none", close=False, opacity=1):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + ("Z" if close else "")
    extra = (f' stroke-dasharray="{dash}"' if dash else "") + (
        f' fill-opacity="{opacity}"' if opacity != 1 else "")
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def arrow(x0, y0, x1, y1, color=INK, width=1.5, dash=""):
    """Straight arrow in pixels, head at (x1, y1)."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    line([(x0, y0), (x1 - 7 * ux, y1 - 7 * uy)], color, width, dash)
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - 4 * uy:.1f} {by + 4 * ux:.1f}'
               f'L{bx + 4 * uy:.1f} {by - 4 * ux:.1f}Z" fill="{color}"/>')


def dot(x, y, color=INK, r=4):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


U = 62                          # pixels per unit
SQUARE = [(0, 0), (1, 0), (1, 1), (0, 1)]
LETTER = [(.3, .15), (.3, .85), (.75, .85), (.75, .7), (.45, .7), (.45, .55), (.65, .55),
          (.65, .4), (.45, .4), (.45, .15)]
PANELS = [  # map, title, bracket, origin in the panel (pixels), canonical?
    (lambda q, p: (q, p), "original cell", "area 1", (65, 135), None),
    (lambda q, p: (p, -q), "{Q} = {p}, {P} = −{q}", "{{{Q}, {P}}} = 1", (65, 100), True),
    (lambda q, p: (2 * q, p / 2), "{Q} = 2{q}, {P} = {p}/2", "{{{Q}, {P}}} = 1", (40, 120), True),
    (lambda q, p: (q, p - .8 * q * q), "{Q} = {q}, {P} = {p} − 0.8{q}²", "{{{Q}, {P}}} = 1",
     (65, 110), True),
    (lambda q, p: (p, q), "{Q} = {p}, {P} = {q}", "{{{Q}, {P}}} = −1", (65, 135), False),
    (lambda q, p: (2 * q, p), "{Q} = 2{q}, {P} = {p}", "{{{Q}, {P}}} = 2", (40, 135), False),
]
SYM = {s: it(s) for s in "QPqp"}


def fine(points, n=8):
    """Subdivide a polygon, so that curved images look curved."""
    res = []
    for (a, b), (c, d) in zip(points, points[1:] + points[:1]):
        res += [(a + (c - a) * i / n, b + (d - b) * i / n) for i in range(n)]
    return res


def area(points):
    """Signed area (shoelace formula)."""
    return sum(a * d - c * b for (a, b), (c, d) in zip(points, points[1:] + points[:1])) / 2


for i, (f, title, bracket, (ox, oy), good) in enumerate(PANELS):
    x0, y0 = 20 + 215 * (i % 3), 40 + 212 * (i // 3)
    color = INK if good is None else BLUE if good else RED
    n = 8 if i == 3 else 1
    X, Y = x0 + ox, y0 + oy

    def pix(points):
        return [(X + U * f(*z)[0], Y - U * f(*z)[1]) for z in fine(points, n)]

    arrow(X - 18, Y, x0 + 185, Y, width=1)
    arrow(X, y0 + 165, X, y0 + 12, width=1)
    line(pix(SQUARE), color, 2, "" if good is not False else "6 4", color, True, 0.13)
    line(pix(LETTER), color, 1, "", color, True, 0.75)
    a, b = ("q", "p") if good is None else ("Q", "P")
    text(x0 + 185, Y + 15, it(a), anchor="end")
    text(X - 7, y0 + 20, it(b), anchor="end")
    text(x0 + 95, y0 - 22, title.format(**SYM), anchor="middle", extra=' font-weight="bold"')
    verdict = "" if good is None else ": canonical" if good else ": not canonical"
    text(x0 + 95, y0 - 6, bracket.format(**SYM) + verdict, color, "middle")
    print(title, "signed area", round(area([f(*z) for z in fine(SQUARE, 200)]), 4))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
