"""Diagrams of the Dyson equation and of the self-energy to second order.

Top: Dyson equation. Bottom: Hartree, Fock and second-order bubble diagrams of the self-energy, and a
reducible diagram that is not part of it. Solid arrows: free Green's function; double lines: full one;
wavy lines: interaction. Purely schematic.
Used by content/condensed-matter-physics/many-body-physics/feynman-diagrams-in-many-body-theory.md.

Writes a small hand-built SVG next to this script.
Run: python figures/condensed-matter-physics/many-body-physics/self-energy-diagrams.py
"""
from math import atan2, cos, degrees, hypot, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 320
g, txt = [], []


def head(x, y, ang):
    g.append(f'<path d="M-5 -4.5L5 0L-5 4.5Z" transform="translate({x:.1f} {y:.1f}) rotate({ang:.0f})" fill="{BLUE}" stroke="none"/>')


def line(x1, y1, x2, y2, full=False):
    if full:
        g.append(f'<path d="M{x1} {y1 - 2.5}H{x2}M{x1} {y1 + 2.5}H{x2}" stroke="{BLUE}" stroke-width="1.8"/>')
    else:
        g.append(f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{BLUE}" stroke-width="2"/>')
    head((x1 + x2) / 2 + 2, (y1 + y2) / 2, degrees(atan2(y2 - y1, x2 - x1)))


def arc(x1, x2, y, ry, up=True, back=False):
    """Half ellipse between two points at height y."""
    rx = abs(x2 - x1) / 2
    g.append(f'<path d="M{x1} {y}A{rx} {ry} 0 0 {1 if up else 0} {x2} {y}" stroke="{BLUE}" stroke-width="2"/>')
    head((x1 + x2) / 2 + (-2 if back else 2), y - ry if up else y + ry, 180 if back else 0)


def wavy(points):
    """Sinusoidal wave along a list of closely spaced points, whole number of periods."""
    s = [0]
    for (a, b), (c, d) in zip(points, points[1:]):
        s.append(s[-1] + hypot(c - a, d - b))
    k = 2 * pi * round(s[-1] / 10) / s[-1]
    out = []
    for i, (x, y) in enumerate(points):
        (a, b), (c, d) = points[max(i - 1, 0)], points[min(i + 1, len(points) - 1)]
        r = hypot(c - a, d - b)
        amp = 3.2 * sin(k * s[i])
        out.append(f"{x - amp * (d - b) / r:.1f},{y + amp * (c - a) / r:.1f}")
    g.append(f'<polyline points="{" ".join(out)}" stroke="{RED}" stroke-width="1.7"/>')


def straight(x1, y1, x2, y2, n=36):
    return [(x1 + (x2 - x1) * i / n, y1 + (y2 - y1) * i / n) for i in range(n + 1)]


def dots(*pts):
    for x, y in pts:
        g.append(f'<circle cx="{x}" cy="{y}" r="3" fill="{INK}" stroke="none"/>')


def t(x, y, s, extra='text-anchor="middle"'):
    txt.append(f'<text x="{x}" y="{y}" {extra}>{s}</text>')


def blob(x, y):
    g.append(f'<circle cx="{x}" cy="{y}" r="17" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
    t(x, y + 5, "Σ", 'text-anchor="middle" font-size="15"')


# Dyson equation
y = 52
line(40, y, 140, y, full=True)
t(90, y + 24, "full G")
t(166, y + 5, "=", 'text-anchor="middle" font-size="18"')
line(192, y, 292, y)
t(242, y + 24, "free G₀")
t(318, y + 5, "+", 'text-anchor="middle" font-size="18"')
line(344, y, 424, y)
line(458, y, 558, y, full=True)
blob(441, y)
t(384, y + 24, "G₀")
t(508, y + 24, "G")
g.append(f'<path d="M20 112H{W - 20}" stroke-width=".6"/>')

yb = 235
# Hartree
line(30, yb, 85, yb)
line(85, yb, 140, yb)
wavy(straight(85, yb, 85, 192))
g.append(f'<circle cx="85" cy="172" r="20" stroke="{BLUE}" stroke-width="2"/>')
head(87, 152, 0)
dots((85, yb), (85, 192))
# Fock
line(180, yb, 215, yb)
line(215, yb, 275, yb)
line(275, yb, 310, yb)
wavy([(245 - 30 * cos(pi * i / 60), yb - 36 * sin(pi * i / 60)) for i in range(61)])
dots((215, yb), (275, yb))
# second order
line(350, yb, 380, yb)
line(380, yb, 450, yb)
line(450, yb, 480, yb)
wavy(straight(380, yb, 380, 175))
wavy(straight(450, yb, 450, 175))
arc(380, 450, 175, 18, True)
arc(380, 450, 175, 18, False, True)
dots((380, yb), (450, yb), (380, 175), (450, 175))
# reducible
line(515, yb, 545, yb)
g.append(f'<path d="M545 {yb}H625" stroke="{BLUE}" stroke-width="2"/>')
head(573, yb, 0)
line(625, yb, 660, yb)
for x in (545, 625):
    wavy(straight(x, yb, x, 194))
    g.append(f'<circle cx="{x}" cy="177" r="17" stroke="{BLUE}" stroke-width="2"/>')
    head(x + 2, 160, 0)
    dots((x, yb), (x, 194))
g.append(f'<path d="M598 {yb - 26}V{yb + 14}" stroke-width="1.6" stroke-dasharray="4 3"/>')
for x, s, s2 in ((85, "(a) direct", "first order"), (245, "(b) exchange", "first order"),
                 (415, "(c) bubble", "second order"), (590, "(d) reducible:", "not part of Σ")):
    t(x, 272, s)
    t(x, 289, s2)
t(598, yb - 32, "cut", 'text-anchor="middle" font-size="11"')
t(20, 138, "Diagrams of the self-energy Σ (the two outer lines are not part of it)", 'text-anchor="start"')
t(20, 22, "Dyson equation", 'text-anchor="start"')

svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H - 20}" width="{W}" height="{H - 20}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">', *g, "</g>", *txt, "</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(svg) + "\n", encoding="utf-8")
