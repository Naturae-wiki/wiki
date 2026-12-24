"""The free path of a ball thrown upwards is the one with the longest proper time.

Left: height against time for trial paths z = 4 h t (T - t)/T^2 between the same two events, with
T = 2 s; the thick one, h = g T^2/8 = 4.905 m, is free fall. Right: proper time gained by a clock on
each trial path over a clock left on the ground, (2 g h T/3 - 8 h^2/(3 T))/c^2, against h.
Used by content/relativity/foundations-of-general-relativity/geodesics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/foundations-of-general-relativity/ball-proper-time.py
"""
from math import hypot
from pathlib import Path

W, H = 660, 330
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

G, T, C = 9.81, 2.0, 299792458.0
FREE = G * T * T / 8                                   # peak of the free path, in metres
TRIALS = [(0, INK, "2 3", "square"), (2, BLUE, "7 4", "triangle"), (FREE, RED, "", "circle"),
          (8, GREEN, "10 3 2 3", "diamond")]


def gain(h):
    """Proper time gained over the clock on the ground, in units of 1e-16 s."""
    return (2 * G * h * T / 3 - 8 * h * h / (3 * T)) / C**2 * 1e16


def p(t, z):
    return 50 + t * 120, 275 - z * 27


def q(h, v):
    return 384 + h * 25, 275 - v * 60


def mark(kind, x, y, color):
    shapes = {"square": [(-5, -5), (5, -5), (5, 5), (-5, 5)], "triangle": [(0, -7), (6, 5), (-6, 5)],
              "diamond": [(0, -7), (6, 0), (0, 7), (-6, 0)]}
    if kind == "circle":
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="{color}"/>'
    return path([(x + a, y + b) for a, b in shapes[kind]], color, 1, close=True, fill=color)


out += [path([p(0, 0), p(2.25, 0)], arrow=True), path([p(0, 0), p(0, 9.2)], arrow=True)]
out += [path([q(0, 0), q(10.6, 0)], arrow=True), path([q(0, 0), q(0, 4.15)], arrow=True)]
for t in (0, 1, 2):
    out += [path([p(t, 0), (p(t, 0)[0], 280)]), text(p(t, 0)[0], 296, str(t))]
for z in (2, 4, 6, 8):
    out += [path([p(0, z), (45, p(0, z)[1])]), text(40, p(0, z)[1] + 5, str(z), anchor="end")]
    out += [path([q(z, 0), (q(z, 0)[0], 280)]), text(q(z, 0)[0], 296, str(z))]
for v in (1, 2, 3):
    out += [path([q(0, v), (379, q(0, v)[1])]), text(374, q(0, v)[1] + 5, str(v), anchor="end")]
out.append(path([q(i / 4, gain(i / 4)) for i in range(40)], INK, 1.6))
out.append(path([q(FREE, 0), q(FREE, gain(FREE))], RED, 1.2, "3 3"))
for h, color, dash, kind in TRIALS:
    pts = [p(i / 12, 4 * h * (i / 12) * (T - i / 12) / T**2) for i in range(25)]
    out.append(path(pts, color, 3 if h == FREE else 2, dash))
    out.append(mark(kind, *p(1, h), color))
    out.append(mark(kind, *q(h, gain(h)), color))
out.append(text(170, 320, "time (s)"))
out.append(text(510, 320, "peak height h of the path (m)"))
out.append(vtext(16, 150, "height (m)"))
out.append(vtext(350, 150, "gained time (10⁻¹⁶ s)"))
out.append(text(q(FREE, 0)[0], q(0, gain(FREE))[1] - 14, "free fall", RED))
out.append(text(p(1, FREE)[0], p(1, FREE)[1] - 11, "free fall", RED))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
