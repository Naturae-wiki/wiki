"""Dirac and Majorana neutrinos at rest, and the two masses of the seesaw matrix.

Left: number of states of a massive neutrino at rest, and which of them carry a lepton number.
Right: absolute eigenvalues of the matrix ((0, m_D), (m_D, M)) against M, in units of the Dirac mass m_D.
Used by content/particle-physics/neutrinos/dirac-and-majorana-masses.md.
Run: python figures/particle-physics/neutrinos/states-and-seesaw.py
"""

from math import log10, sqrt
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

def state(x, y, up, label, color):
    """A particle at rest: circle with a spin arrow and its name."""
    a, b = (y + 24, y - 24) if up else (y - 24, y + 24)
    t = 7 if up else -7
    out.append(line([(x, a), (x, b)], color))
    out.append(line([(x - 5, b + t), (x, b), (x + 5, b + t)], color))
    out.append(f'<circle cx="{x}" cy="{y}" r="12" fill="#fff" stroke="{color}" stroke-width="2"/>')
    out.append(text(x, y + 4, label, "middle", color))


out = [text(20, 24, "Dirac: four states"), text(20, 176, "Majorana: two states")]
for x, up, s, c in ((60, True, "ν", BLUE), (110, False, "ν", BLUE), (190, True, "ν̄", RED), (240, False, "ν̄", RED)):
    state(x, 72, up, s, c)
out.append(text(85, 122, "L = +1", "middle", BLUE))
out.append(text(215, 122, "L = −1", "middle", RED))
for x, up in ((125, True), (175, False)):
    state(x, 224, up, "ν", GREEN)
out.append(text(150, 274, "L not conserved", "middle", GREEN))
R = Axes((380, 24, 640, 256), (0.1, 1e4), (1e-4, 1e4), logx=True, logy=True)
out.append(R.frame([(10**n, sup(n) if abs(n) > 1 else f"{10**n:g}") for n in range(-1, 5)],
                   [(10**n, sup(n) if n else "1") for n in range(-4, 5, 2)],
                   "Majorana mass M / Dirac mass",
                   "neutrino mass / Dirac mass"))
xs = [10 ** (i / 12 - 1) for i in range(61)]
heavy = lambda m: (m + sqrt(m * m + 4)) / 2
out.append(R.curve(heavy, xs, RED))
out.append(R.curve(lambda m: 1 / heavy(m), xs, BLUE, "7 4"))
out.append(text(R.x(60), R.y(700), "heavy ≈ M", "end", RED))
out.append(text(R.x(60), R.y(1.5e-3), "light ≈ (Dirac mass)²/M", "end", BLUE))
out.append(text(R.x(0.13), R.y(6), "nearly equal", size=11))
save(out, 660, 305)
