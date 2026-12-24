"""Space-time inversion of a decay, and the precision of particle-antiparticle comparisons.

Left: pi+ -> mu+ nu in the (x, ct) plane and its CPT image, obtained by sending every point (x, ct)
to (-x, -ct) and every particle to its antiparticle. Right: relative precision reached when a
property of a particle is compared with that of its antiparticle, on a logarithmic scale
(arXiv:2311.16006 for the proton; 6.3e-19 GeV of arXiv:hep-ex/0610034 over the kaon mass).
Used by content/particle-physics/symmetries/cpt-theorem.md.
Run: python figures/particle-physics/symmetries/cpt-inversion-and-tests.py
"""

from math import log10
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


def text(x, y, s, anchor="start", color=INK, size=12, box=0):
    """Text at (x, y); box > 0 puts a white rectangle of that width behind it."""
    left = {"start": x, "middle": x - box / 2, "end": x - box}[anchor]
    rect = f'<rect x="{left - 2:.1f}" y="{y - 11:.1f}" width="{box + 4}" height="15" fill="#fff"/>'
    return (rect if box else "") + (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" '
                                    f'fill="{color}" font-size="{size}">{s}</text>')


def line(pts, color=INK, dash="", width=2):
    """Polyline through pixel points."""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


class Axes:
    """Linear or logarithmic plot frame mapping data to pixels."""

    def __init__(self, box, xlim, ylim, logx=False, logy=False):
        self.x0, self.y0, self.x1, self.y1 = box  # left, top, right, bottom
        self.fx = log10 if logx else float
        self.fy = log10 if logy else float
        self.xlim, self.ylim = [self.fx(v) for v in xlim], [self.fy(v) for v in ylim]

    def x(self, v):
        a, b = self.xlim
        return self.x0 + (self.fx(v) - a) / (b - a) * (self.x1 - self.x0)

    def y(self, v):
        a, b = self.ylim
        return self.y1 - (self.fy(v) - a) / (b - a) * (self.y1 - self.y0)

    def curve(self, f, xs, color, dash="", width=2):
        """Curve y = f(x), keeping the points inside the frame."""
        pts = [(self.x(v), self.y(f(v))) for v in xs]
        return line([p for p in pts if self.y0 - 1 <= p[1] <= self.y1 + 1], color, dash, width)

    def frame(self, xticks, yticks, xlabel, ylabel):
        """Axes with (value, label) ticks."""
        out = [line([(self.x0, self.y0), (self.x0, self.y1), (self.x1, self.y1)], width=1)]
        for v, s in xticks:
            out.append(line([(self.x(v), self.y1), (self.x(v), self.y1 + 4)], width=1))
            out.append(text(self.x(v), self.y1 + 17, s, "middle"))
        for v, s in yticks:
            out.append(line([(self.x0 - 4, self.y(v)), (self.x0, self.y(v))], width=1))
            out.append(text(self.x0 - 7, self.y(v) + 4, s, "end"))
        out.append(text((self.x0 + self.x1) / 2, self.y1 + 36, xlabel, "middle"))
        out.append(f'<text transform="translate({self.x0 - 42} {(self.y0 + self.y1) / 2:.0f}) '
                   f'rotate(-90)" text-anchor="middle">{ylabel}</text>')
        return "\n".join(out)


def save(out, w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
            f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" '
            f'fill="{INK}" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text(
        "\n".join([head, *out, "</svg>"]) + "\n", encoding="utf-8")


def sup(n):
    """Power of ten as text."""
    return "10" + str(n).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))


CX, CY, S = 165, 160, 42  # centre and scale of the space-time diagram


def pt(x, t):
    return CX + S * x, CY - S * t


def track(a, b, color, dash=""):
    """World line from a to b (b later) with an arrow head at 60 % of its length."""
    (x0, y0), (x1, y1) = pt(*a), pt(*b)
    n = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    mx, my = x0 + 0.6 * (x1 - x0), y0 + 0.6 * (y1 - y0)
    head = [(mx + 6 * ux, my + 6 * uy), (mx - 5 * ux - 5 * uy, my - 5 * uy + 5 * ux),
            (mx - 5 * ux + 5 * uy, my - 5 * uy - 5 * ux)]
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in head)
    return line([(x0, y0), (x1, y1)], color, dash) + f'<polygon points="{p}" fill="{color}"/>'


neg = lambda p: (-p[0], -p[1])
dot = lambda p, c: '<circle cx="{:.1f}" cy="{:.1f}" r="4" fill="{}"/>'.format(*pt(*p), c)
start, vertex, mu, nu = (0.55, 0.3), (1.25, 1.5), (0.95, 2.9), (2.65, 2.9)
out = [line([pt(-3.2, 0), pt(3.2, 0)], width=1), line([pt(0, -3.1), pt(0, 3.1)], width=1),
       text(CX + S * 3.2, CY + 16, "x", "end"), text(CX - 7, CY - S * 2.95, "ct", "end")]
for a, b in ((start, vertex), (vertex, mu), (vertex, nu)):
    out.append(track(a, b, BLUE))
    out.append(track(neg(b), neg(a), RED, "7 4"))
out += [dot(vertex, BLUE), dot(neg(vertex), RED)]
labels = [((1.12, 0.62), "π⁺", BLUE, "start"), ((0.88, 2.2), "μ⁺", BLUE, "end"),
          ((2.25, 2.1), "ν", BLUE, "start"), ((-1.12, -0.85), "π⁻", RED, "end"),
          ((-0.88, -2.45), "μ⁻", RED, "start"), ((-2.25, -2.3), "ν̄", RED, "end")]
out += [text(*pt(*p), s, a, c, 14) for p, s, c, a in labels]
out.append(text(CX - S * 3.2, 45, "decay", color=BLUE))
out.append(text(CX + S * 3.2, 282, "CPT image", "end", RED))
X0, X1, TOP, BOT = 385, 640, 30, 250
xp = lambda v: X0 + (log10(v) + 20) / 14 * (X1 - X0)
out.append(line([(X0, TOP), (X0, BOT), (X1, BOT)], width=1))
for n in range(-20, -5, 2):
    out.append(line([(xp(10.0**n), BOT), (xp(10.0**n), BOT + 4)], width=1))
    if n % 4 == 0:
        out.append(text(xp(10.0**n), BOT + 18, sup(n), "middle"))
out.append(text((X0 + X1) / 2, BOT + 38, "relative precision (smaller is better)", "middle"))
tests = [("p, p̄ magnetic moments", 1.5e-9, GREEN), ("p, p̄ charge-to-mass ratios", 16e-12, BLUE),
         ("K⁰, K̄⁰ masses", 6.3e-19 / 0.497611, RED)]
for i, (s, v, col) in enumerate(tests):
    y = 72 + 65 * i
    out.append(line([(xp(v), y), (X1, y)], col, "2 3", 1.5))
    out.append(f'<circle cx="{xp(v):.1f}" cy="{y}" r="5" fill="{col}"/>')
    out.append(text(X1, y - 12, s, "end", col))
save(out, 660, 300)
