"""Flat spacetime in the coordinates of an accelerated rocket.

Left: lines of constant rocket height h (hyperbolas, solid) and constant rocket time T (dashed),
drawn on a Minkowski diagram, with one light ray. Right: the same lines and the same ray with h and T
as the axes, and light cones whose slope changes with h, because g_TT = -(1 + alpha h/c^2)^2.
Units: c^2/alpha for lengths, c/alpha for times.
Used by content/relativity/foundations-of-general-relativity/curved-spacetime.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/foundations-of-general-relativity/rocket-coordinates.py
"""
from math import cosh, hypot, log, sinh
from pathlib import Path

W, H = 660, 350
INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py


def path(pts, color=INK, width=1.5, dash="", arrow=False, close=False, fill="none"):
    """Polyline through pixel points, optionally with an arrowhead at its end."""
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else "")
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    s = f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>'
    if arrow:
        (x0, y0), (x1, y1) = pts[-2:]
        n = hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / n, (y1 - y0) / n
        s += (f'<polygon points="{x1:.1f},{y1:.1f} {x1 - 9 * ux - 4 * uy:.1f},{y1 - 9 * uy + 4 * ux:.1f} '
              f'{x1 - 9 * ux + 4 * uy:.1f},{y1 - 9 * uy - 4 * ux:.1f}" fill="{color}"/>')
    return s


def text(x, y, s, color=INK, anchor="middle", size=13):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


def vtext(x, y, s):
    return f'<text transform="translate({x:.1f} {y:.1f}) rotate(-90)" text-anchor="middle">{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

HS = [0, .25, .5, .75, 1]        # heights of the grid lines
TS = [0, .25, .5, .75, 1]        # rocket times of the grid lines


def p(x, w):
    """Left panel: inertial coordinates (x, ct) -> pixels."""
    return 40 + (x - .8) * 112, 300 - w * 112


def q(h, t):
    """Right panel: rocket coordinates (h, cT) -> pixels."""
    return 420 + h * 200, 300 - t * 200


def inertial(h, t):
    """Inertial coordinates (x, ct) of the event with rocket coordinates (h, cT)."""
    return (1 + h) * cosh(t), (1 + h) * sinh(t)


fine = [i / 20 for i in range(21)]
for h in HS:
    out.append(path([p(*inertial(h, t)) for t in fine], BLUE, 2.6 if h == 0 else 1.3))
    out.append(path([q(h, 0), q(h, 1)], BLUE, 2.6 if h == 0 else 1.3))
for t in TS:
    out.append(path([p(*inertial(0, t)), p(*inertial(1, t))], INK, 1.2, "5 3"))
    out.append(path([q(0, t), q(1, t)], INK, 1.2, "5 3"))

# The same light ray, emitted from the floor at T = 0: straight on the left, curved on the right.
ray = [i * log(2) / 20 for i in range(21)]
out.append(path([p(*inertial(0, 0)), p(*inertial(1, log(2)))], OCHRE, 4))
out.append(path([q(2.718281828**t - 1, t) for t in ray], OCHRE, 4))

# Light cones in the right panel: |dh / d(cT)| = 1 + h.
for h in (0.125, .875):
    s, x0, t0 = .1, h, .85
    for sign in (1, -1):
        out.append(path([q(x0 - sign * s * (1 + h) * .62, t0 - s * .62), q(x0 + sign * s * (1 + h) * .62, t0 + s * .62)], RED, 2))

out += [path([p(.8, 0), p(3.25, 0)], arrow=True), path([p(.8, 0), p(.8, 2.45)], arrow=True)]
out.append(text(p(2, 0)[0], 332, 'x (inertial)'))
out.append(vtext(24, p(0, 1.2)[1], 'ct (inertial)'))
out.append(text(*p(1.0, -.13), "1"))
out.append(text(*p(2.0, -.13), "2"))
out.append(text(p(1.27, 1.3)[0], p(1.27, 1.3)[1], "floor", BLUE, "end"))
out.append(text(p(3.02, 2.35)[0], p(3.02, 2.35)[1] - 8, "ceiling", BLUE, "end"))
out.append(text(p(2.12, .3)[0], p(2.12, .3)[1], 'T constant', INK, "start"))
out += [path([q(0, 0), q(1.12, 0)], arrow=True), path([q(0, 0), q(0, 1.3)], arrow=True)]
out.append(text(q(.5, 0)[0], 332, 'height h in the rocket'))
out.append(vtext(385, q(0, .6)[1], 'rocket time cT'))
for v in (0, 1):
    out.append(text(q(v, 0)[0], 317, str(v)))
    out.append(text(410, q(0, v)[1] + 5, str(v), anchor="end"))
out.append(text(170, 18, "inertial coordinates"))
out.append(text(530, 18, "rocket coordinates"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
