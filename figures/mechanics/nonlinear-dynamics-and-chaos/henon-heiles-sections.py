"""Poincare sections of the Henon-Heiles system at the energies 1/12, 1/8 and 1/6.

Each point is a crossing of the plane x = 0 with p_x > 0, drawn in the (y, p_y) plane; the outer
line is the boundary of the region allowed by the energy. Regular orbits in blue (at 1/12 the one
started at (-0.12, 0) is in fact in a very thin chaotic layer), one chaotic
orbit per panel in red (larger dots). The integrator
keeps the energy to better than 1e-5. The third panel is just below 1/6.

Used by content/mechanics/nonlinear-dynamics-and-chaos/hamiltonian-chaos.md. Hand-built SVG, no matplotlib.
Run: python figures/mechanics/nonlinear-dynamics-and-chaos/henon-heiles-sections.py
"""
from math import cos, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # figures/naturae.py
W, H = 660, 300


class Panel:
    """Maps data coordinates to pixels in the box (left, top, right, bottom)."""

    def __init__(self, box, xr, yr):
        self.box, self.xr, self.yr = box, xr, yr

    def x(self, v):
        l, _, r, _ = self.box
        return l + (v - self.xr[0]) / (self.xr[1] - self.xr[0]) * (r - l)

    def y(self, v):
        _, t, _, b = self.box
        return b - (v - self.yr[0]) / (self.yr[1] - self.yr[0]) * (b - t)

    def line(self, pts, color=INK, width=1.5, dash=""):
        """Polyline through data points, rounded to 0.1 px."""
        d = "M" + "L".join(f"{self.x(a):.1f} {self.y(b):.1f}" for a, b in pts)
        d = d.replace(".0 ", " ").replace(".0L", "L")
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'

    def dots(self, pts, color=INK, size=1.5):
        """Many points as one path of zero-length closed strokes, on a half-pixel grid."""
        grid = sorted({(round(2 * self.y(b)) // 8, round(2 * self.x(a)), round(2 * self.y(b)))
                       for a, b in pts})
        d, last = "", (0, 0)
        for _, a, b in grid:
            dx, dy = a - last[0], b - last[1]
            d += f"m{dx}{'' if dy < 0 else ' '}{dy}z"
            last = (a, b)
        return (f'<path transform="scale(.5)" d="{d}" fill="none" stroke="{color}" '
                f'stroke-width="{2 * size}" stroke-linecap="round"/>')

    def frame(self, xticks, yticks):
        """Axes on the left and bottom, with (value, label) ticks."""
        l, t, r, b = self.box
        d = f"M{l} {t}V{b}H{r}"
        d += "".join(f"M{self.x(v):.1f} {b}v4" for v, _ in xticks)
        d += "".join(f"M{l} {self.y(v):.1f}h-4" for v, _ in yticks)
        out = [f'<path d="{d}" fill="none" stroke="{INK}"/>']
        out += [text(self.x(v), b + 17, s, "middle") for v, s in xticks]
        out += [text(l - 7, self.y(v) + 4, s, "end") for v, s in yticks]
        return "\n".join(out)


def text(x, y, s, anchor="start", color=INK, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


def vtext(x, y, s):
    return f'<text transform="translate({x} {y:.0f}) rotate(-90)" text-anchor="middle">{s}</text>'


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def deriv(s):
    x, y, px, py = s
    return px, py, -x - 2 * x * y, -y - x * x + y * y


def rk4(s, h):
    a = deriv(s)
    b = deriv([u + h / 2 * v for u, v in zip(s, a)])
    c = deriv([u + h / 2 * v for u, v in zip(s, b)])
    d = deriv([u + h * v for u, v in zip(s, c)])
    return [u + h / 6 * (p + 2 * q + 2 * r + w) for u, p, q, r, w in zip(s, a, b, c, d)]


def section(energy, y, py, n, h=0.05):
    """n successive upward crossings of x = 0, starting from the section point (y, py)."""
    s = [0.0, y, sqrt(2 * energy - py * py - y * y + 2 * y ** 3 / 3), py]
    pts = []
    while len(pts) < n:
        new = rk4(s, h)
        if s[0] < 0 <= new[0]:
            t = h * s[0] / (s[0] - new[0])      # secant step, then two Newton corrections
            for _ in range(2):
                z = rk4(s, t)
                t -= z[0] / z[2]
            z = rk4(s, t)
            pts.append((z[1], z[3]))
        s = new
    return pts


def boundary(energy):
    """Curve p_y^2 = 2 E - y^2 + 2 y^3 / 3, where p_x = 0."""
    def room(y):
        return 2 * energy - y * y + 2 * y ** 3 / 3
    ends = []
    for sign in (-1, 1):
        a, b = 0.0, sign * 1.0
        for _ in range(50):
            m = (a + b) / 2
            a, b = (m, b) if room(m) > 0 else (a, m)
        ends.append(a)
    ys = [(ends[0] + ends[1]) / 2 - (ends[1] - ends[0]) / 2 * cos(pi * i / 36) for i in range(37)]
    top = [(y, sqrt(max(0.0, room(y)))) for y in ys]
    return top + [(y, -p) for y, p in top[::-1]]


CASES = [
    ("1/12", 1 / 12, [(0.1, 0), (0.2, 0), (-0.05, 0), (-0.12, 0), (-0.2, 0), (-0.27, 0), (0, 0.33), (0, 0.27), (0, 0.2), (0, -0.33), (0, -0.27), (0, -0.2)], 36, (0, 0), 0),
    ("1/8", 1 / 8, [(0.2, 0), (0.1, 0), (-0.12, 0), (-0.28, 0), (-0.32, 0), (0, 0.24), (0, -0.24), (0, 0.2), (0, -0.2)], 36, (-0.2, 0), 420),
    ("1/6", 1 / 6 - 1e-9, [(0.08, 0), (0.16, 0), (0.45, 0), (0.55, 0)], 36, (0, 0.12), 480),
]
out = []
for i, (name, energy, starts, n, wild, m) in enumerate(CASES):
    left = 46 + 210 * i
    box = Panel((left, 34, left + 188, 246), (-0.55, 1.05), (-0.62, 0.62))
    out.append(box.frame([(-0.5, "−0.5"), (0, "0"), (0.5, "0.5"), (1, "1")],
                         [(-0.5, "−0.5"), (0, "0"), (0.5, "0.5")] if i == 0 else []))
    out.append(box.line(boundary(energy), INK, 1.2))
    out.append(box.dots([pt for y, p in starts for pt in section(energy, y, p, n)], BLUE, 1.2))
    if m:
        out.append(box.dots(section(energy, *wild, m), RED, 1.5))
    out.append(text(left + 94, 20, f"{it('E')} = {name}", "middle"))
    out.append(text(left + 94, 285, f"position {it('y')}", "middle"))
out.append(vtext(12, 140, f"momentum {it('p')}<tspan dy='3' font-size='11' font-style='italic'>y</tspan>"))

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">\n' + "\n".join(out) + "\n</svg>\n")
Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")
