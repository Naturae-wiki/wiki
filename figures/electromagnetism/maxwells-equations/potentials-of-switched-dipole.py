"""One field, two gauges: a dipole switched on at t = 0, observed on its axis at distance r.

The moment rises smoothly from 0 to p in the time 0.6 r/c. Top: the scalar potential in the Coulomb
gauge follows the dipole at once, in the Lorenz gauge with the delay r/c. Bottom: in the Coulomb
gauge -d(phi)/dr is instantaneous too, but -dA/dt cancels it until r/c, so the field is retarded.
Units: p/(4 pi eps0 r^2) for the potential, p/(4 pi eps0 r^3) for the field, r/c for the time.
Used by content/electromagnetism/maxwells-equations/potentials-and-gauges.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/maxwells-equations/potentials-of-switched-dipole.py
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


RISE = 0.6


def p(t):
    """Dipole moment: a smooth step."""
    x = min(max(t / RISE, 0), 1)
    return x**3 * (10 - 15 * x + 6 * x * x)


def dp(t):
    x = min(max(t / RISE, 0), 1)
    return 30 * x * x * (1 - x) ** 2 / RISE


X0, X1, T0, T1 = 62, 470, -0.3, 2.2


def px(t):
    return X0 + (t - T0) / (T1 - T0) * (X1 - X0)


ts = [T0 + (T1 - T0) * i / 100 for i in range(101)]
tick = [(px(t), f"{t:g}") for t in (0, 0.5, 1, 1.5, 2)]


def panel(ybot, ytop, lo, hi, yt, curves):
    def py(v):
        return ybot - (v - lo) / (hi - lo) * (ybot - ytop)
    axes(X0, ybot, X1, ytop, tick, [(py(v), f"{v:g}".replace("-", "−")) for v in yt])
    if lo < 0:
        line([(X0, py(0)), (X1, py(0))], INK, 0.8)
    line([(px(1), ybot), (px(1), ytop)], INK, 1, "2 3")
    for f, color, dash, w in curves:
        line([(px(t), py(f(t))) for t in ts], color, w, dash)
    return py


def phi_c(t):
    return p(t)


def phi_l(t):
    return p(t - 1) + dp(t - 1)


def total(t):
    return 2 * p(t - 1) + 2 * dp(t - 1)


a = panel(150, 26, 0, 4.4, (0, 1, 2, 3, 4), [(phi_l, RED, "", 2.2), (phi_c, BLUE, "7 4", 2.2)])
text(X0 - 48, 14, "scalar potential on the axis", "start")
text(px(0.25), a(1.35), "Coulomb gauge", "start", BLUE)
text(px(1.42), a(3.2), "Lorenz gauge", "start", RED)
b = panel(370, 206, -2.6, 8.6, (-2, 0, 2, 4, 6, 8),
          [(total, INK, "", 2.4), (lambda t: 2 * p(t), BLUE, "7 4", 2), (lambda t: total(t) - 2 * p(t), GREEN, "2 3", 2.2)])
text(X0 - 48, 194, "field on the axis, split in the Coulomb gauge", "start")
text(px(0.12), b(2.7), "−∂φ/∂r", "start", BLUE)
text(px(0.36), b(-1.45), "−∂A/∂t", "start", GREEN)
text(px(1.43), b(6.6), "E, their sum", "start")
text((X0 + X1) / 2, 404, "time after switching on, in units of r/c")
# sketch
text(570, 40, "set-up")
arrow(570, 330, 570, 286, INK, 3, 11)
text(584, 314, "p(t)", "start")
line([(570, 280), (570, 118)], INK, 1, "4 3")
dot(570, 112, 5, RED)
text(582, 108, "observer", "start", RED)
line([(550, 306), (550, 112)], INK, 1)
head(550, 112, -pi / 2, INK, 8)
head(550, 306, pi / 2, INK, 8)
text(540, 214, "r", "end", italic=True)
text(572, 360, "dipole switched on")
text(572, 377, "at time 0")
write(660, 416)
