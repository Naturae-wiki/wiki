"""Bifurcation diagrams of the standard normal forms and of the bead on a rotating hoop.

Solid: stable states; dashed: unstable states. All branches come from the exact formulas.
Used by content/mechanics/nonlinear-dynamics-and-chaos/bifurcations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/nonlinear-dynamics-and-chaos/bifurcation-diagrams.py
"""
from math import *
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=None, extra=""):
    fill = f' fill="{color}"' if color else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}"{fill}{extra}>{s}</text>')


def line(pts, color=INK, w=1.6, dash="", extra=""):
    """Polyline through pixel points."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    out.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{w}"{d}{extra}/>')


def head(x, y, dx, dy, color=INK, s=5):
    """Arrowhead at pixel (x, y) pointing along (dx, dy)."""
    n = hypot(dx, dy)
    a, b = dx / n * s, dy / n * s
    out.append(f'<path d="M{x + a:.1f} {y + b:.1f}L{x - a - b * .8:.1f} {y - b + a * .8:.1f}'
               f'L{x - a + b * .8:.1f} {y - b - a * .8:.1f}z" fill="{color}"/>')


def dot(x, y, color=INK, filled=True, r=4.5):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color if filled else "#fff"}" '
               f'stroke="{color}" stroke-width="1.6"/>')


def save(w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
           f'stroke-linejoin="round">\n' + "\n".join(out) + "\n</svg>\n")
    Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")


PW, PH = 190, 150        # panel size


def panel(col, row, title, eq, xl, yl, xr, yr):
    """Frame of one panel; returns the map from data to pixels."""
    x0, y0 = 22 + col * 216, 40 + row * 214
    out.append(f'<path d="M{x0} {y0}V{y0 + PH}H{x0 + PW}" fill="none" stroke="{INK}"/>')
    text(x0 + PW / 2, y0 - 22, title, "middle", extra=' font-weight="bold"')
    text(x0 + PW / 2, y0 - 6, eq, "middle")
    text(x0 + PW, y0 + PH + 16, xl, "end")
    text(x0 - 6, y0 + 10, yl, "end")

    def to(x, y):
        return (x0 + (x - xr[0]) / (xr[1] - xr[0]) * PW, y0 + PH - (y - yr[0]) / (yr[1] - yr[0]) * PH)
    zx = to(0, 0)[0]
    if xr[0] < 0:
        out.append(f'<path d="M{zx:.1f} {y0 + PH}v4" stroke="{INK}"/>')
        text(zx, y0 + PH + 16, "0", "middle")
    return to


def branch(to, g, a, b, stable, n=24):
    """Branch parametrised by s in [a, b]: g(s) gives (parameter, state)."""
    pts = [to(*g(a + (b - a) * k / n)) for k in range(n + 1)]
    line(pts, BLUE if stable else RED, 2.4 if stable else 2, "" if stable else "6 4")


def arrows(to, items):
    """Small vertical arrows showing which way the state moves."""
    for x, y0, y1 in items:
        a, b = to(x, y0), to(x, y1)
        line([a, b], INK, 1)
        head(b[0], b[1], 0, b[1] - a[1], INK, 3.5)


R1, R2 = (-1, 1), (-1.15, 1.15)
mu, x = it("μ"), it("x")
t = panel(0, 0, "saddle-node", f"{x}′ = {mu} − {x}²", mu, x, R1, R2)
branch(t, lambda s: (s * s, s), 0, 1, True)
branch(t, lambda s: (s * s, s), 0, -1, False)
arrows(t, [(-.5, .55, -.55), (.6, .1, .5), (.6, -.95, -1.1), (.6, 1.1, .95)])
t = panel(1, 0, "transcritical", f"{x}′ = {mu}{x} − {x}²", mu, x, R1, R2)
branch(t, lambda s: (s, 0), -1, 0, True, 1)
branch(t, lambda s: (s, 0), 0, 1, False, 1)
branch(t, lambda s: (s, s), -1, 0, False, 1)
branch(t, lambda s: (s, s), 0, 1, True, 1)
arrows(t, [(-.6, .7, .2), (-.6, -.5, -.15), (.6, .12, .45), (.6, 1.1, .75)])
t = panel(2, 0, "supercritical pitchfork", f"{x}′ = {mu}{x} − {x}³", mu, x, R1, R2)
branch(t, lambda s: (s, 0), -1, 0, True, 1)
branch(t, lambda s: (s, 0), 0, 1, False, 1)
for sg in (1, -1):
    branch(t, lambda s: (s * s, sg * s), 0, 1, True)
    arrows(t, [(-.55, sg * .75, sg * .2), (.6, sg * .12, sg * .6)])

# Subcritical pitchfork with a stabilising fifth-order term: mu = x^4 - x^2 on the side branches.
t = panel(0, 1, "subcritical pitchfork", f"{x}′ = {mu}{x} + {x}³ − {x}⁵", mu, x, (-.5, .3), (-1.35, 1.35))
branch(t, lambda s: (s, 0), -.5, 0, True, 1)
branch(t, lambda s: (s, 0), 0, .3, False, 1)
for sg in (1, -1):
    branch(t, lambda s: (s ** 4 - s ** 2, sg * s), 0, sqrt(.5), False)
    branch(t, lambda s: (s ** 4 - s ** 2, sg * s), sqrt(.5), sqrt((1 + sqrt(2.2)) / 2), True)
arrows(t, [(.03, .1, .9), (-.27, .6, .1)])
p = t(.03, .5)
text(p[0] + 6, p[1] + 4, "jump up")
p = t(-.27, .36)
text(p[0] - 6, p[1] + 4, "drop", "end")

t = panel(1, 1, "supercritical Hopf", f"{it('r')}′ = {mu}{it('r')} − {it('r')}³", mu, it("r"), R1, (0, 1.15))
branch(t, lambda s: (s, 0), -1, 0, True, 1)
branch(t, lambda s: (s, 0), 0, 1, False, 1)
branch(t, lambda s: (s * s, s), 0, 1, True)
arrows(t, [(-.85, .6, .12), (.6, .12, .62), (.6, 1.12, .9)])
p = t(.12, .5)
text(p[0] - 4, p[1] - 14, "limit cycle", "end", BLUE)

om = it("Ω")
t = panel(2, 1, "bead on a hoop", f"cos {it('θ')}* = {it('g')}/({it('R')}{om}²)", f"{om} (rad/s)", f"{it('θ')}*", (0, 25), (-95, 95))
OC = sqrt(98.1)
branch(t, lambda s: (s, 0), 0, OC, True, 1)
branch(t, lambda s: (s, 0), OC, 25, False, 1)
for sg in (1, -1):
    branch(t, lambda s: (OC + s * s, sg * degrees(acos(98.1 / (OC + s * s) ** 2))), 0, sqrt(25 - OC), True)
    p = t(15, sg * degrees(acos(.436)))
    dot(*p, OCHRE, r=4)
p = t(15, 64.15)
text(p[0] + 7, p[1] + 16, "64°")
for v in (0, 9.9):
    p = t(v, -95)
    text(p[0], p[1] + 16, f"{v:g}", "middle")
    out.append(f'<path d="M{p[0]:.1f} {p[1]:.1f}v4" stroke="{INK}"/>')
line([(196, 437), (226, 437)], BLUE, 2.4)
text(232, 441, "stable")
line([(336, 437), (366, 437)], RED, 2, "6 4")
text(372, 441, "unstable")
save(660, 450)
