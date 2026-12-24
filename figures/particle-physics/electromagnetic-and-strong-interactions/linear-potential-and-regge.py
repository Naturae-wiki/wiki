"""Potential energy of a heavy quark-antiquark pair, and the Regge trajectory of light mesons.

Left: V(r) = -0.4 hbar c / r + sigma r with sigma = 0.18 GeV^2, its two parts, and the distance
1.25 fm at which a lattice computation finds that the string breaks (arXiv:hep-lat/0505012).
Right: spin against squared mass for rho(770), a2(1320), rho3(1690), a4(1970) with PDG masses,
and the least-squares line.
Used by content/particle-physics/electromagnetic-and-strong-interactions/confinement.md.
Run: python figures/particle-physics/electromagnetic-and-strong-interactions/linear-potential-and-regge.py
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


HC = 0.19732698  # GeV fm
SIG = 0.18 / HC  # GeV/fm
L = Axes((65, 25, 330, 260), (0, 1.8), (-1, 1.6))
R = Axes((400, 25, 645, 260), (0, 5), (0, 5))
coul = lambda r: -0.4 * HC / r
v = lambda r: coul(r) + SIG * r
near = [0.05 + i * 0.012 for i in range(101)]  # up to 1.25 fm
far = [1.25 + i * 0.05 for i in range(12)]
level = v(1.25)
out = [L.frame([(t / 10, f"{t / 10:g}") for t in range(0, 19, 3)],
               [(t / 2, f"{t / 2:g}".replace("-", "−")) for t in range(-2, 4)],
               "separation r (fm)", "V (GeV)"),
       line([(L.x(0), L.y(0)), (L.x(1.8), L.y(0))], width=0.6),
       L.curve(lambda r: SIG * r, [0, 1.25], GREEN, "2 3"),
       L.curve(coul, near, RED, "8 4"), L.curve(v, near, BLUE, width=2.5),
       L.curve(v, [r for r in far if v(r) < 1.6], BLUE, "3 5", 1.2),
       line([(L.x(1.25), L.y(level)), (L.x(1.8), L.y(level))], INK, width=2.5),
       text(L.x(0.42), L.y(0.75), "linear part", "middle", GREEN),
       text(L.x(0.85), L.y(-0.3), "Coulomb part", color=RED),
       text(L.x(0.78), L.y(0.42), "V", color=BLUE, size=14),
       text(L.x(1.8), L.y(level) + 17, "two mesons", "end")]
m = {"ρ": (0.77526, 1), "a₂": (1.3182, 2), "ρ₃": (1.6888, 3), "a₄": (1.967, 4)}
x, y = [a * a for a, _ in m.values()], [j for _, j in m.values()]
mx, my = sum(x) / 4, sum(y) / 4
slope = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
out += [R.frame([(t, str(t)) for t in range(6)], [(t, str(t)) for t in range(6)],
                "M² (GeV²)", "spin J"),
        R.curve(lambda q: my + slope * (q - mx), [0, 4.9], RED, "8 4")]
for s, a, j in zip(m, x, y):
    out.append(f'<circle cx="{R.x(a):.1f}" cy="{R.y(j):.1f}" r="5" fill="{BLUE}"/>')
    out.append(text(R.x(a) + 8, R.y(j) + 14, s, color=BLUE, size=14))
out.append(text(R.x(0.2), R.y(4.5), f"slope {slope:.2f} GeV⁻²", color=RED))
save(out, 660, 310)
