"""Angular distributions of lowest-order QED processes.

Left: (s / alpha^2) dsigma/dOmega with masses neglected, for Bhabha scattering, for e mu -> e mu
and for e+ e- -> mu+ mu-. Right: the Klein-Nishina cross section of Compton scattering in units
of r_e^2 = (alpha / m)^2 for three photon energies k = omega / m.
Used by content/particle-physics/electromagnetic-and-strong-interactions/phenomenological-qed.md.
Run: python figures/particle-physics/electromagnetic-and-strong-interactions/qed-angular-distributions.py
"""

from math import cos, log10, radians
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


def bhabha(c):
    """(s / alpha^2) dsigma/dOmega; t = -s(1-c)/2, u = -s(1+c)/2."""
    t, u = -(1 - c) / 2, -(1 + c) / 2
    return 0.5 * ((1 + u * u) / t**2 + 2 * u * u / t + t * t + u * u)


def emu(c):
    t, u = -(1 - c) / 2, -(1 + c) / 2
    return 0.5 * (1 + u * u) / t**2


def mumu(c):
    return (1 + c * c) / 4


def klein_nishina(theta, k):
    c = cos(radians(theta))
    r = 1 / (1 + k * (1 - c))
    return 0.5 * r * r * (r + 1 / r - 1 + c * c)


L = Axes((62, 30, 318, 270), (-1, 1), (0.1, 1000), logy=True)
R = Axes((402, 30, 646, 270), (0, 180), (0, 1.4))
cs = [-1 + i / 50 for i in range(99)]
out = [L.frame([(-1, "−1"), (-0.5, "−0.5"), (0, "0"), (0.5, "0.5"), (1, "1")],
               [(10**n, sup(n) if n not in (0, 1) else str(10**n)) for n in range(-1, 4)],
               "cos θ", "(s / α²) dσ/dΩ"),
       L.curve(bhabha, cs, RED), L.curve(emu, cs, BLUE, "8 4"), L.curve(mumu, cs, GREEN, "2 3")]
for i, (s, color, dash) in enumerate([("e⁺e⁻ → e⁺e⁻ (Bhabha)", RED, ""), ("e⁻μ⁻ → e⁻μ⁻", BLUE, "8 4"),
                                      ("e⁺e⁻ → μ⁺μ⁻", GREEN, "2 3")]):
    out += [line([(74, 44 + 19 * i), (102, 44 + 19 * i)], color, dash), text(108, 48 + 19 * i, s)]
out.append(R.frame([(0, "0"), (45, "45"), (90, "90"), (135, "135"), (180, "180")],
                   [(v, f"{v:g}") for v in (0, 0.25, 0.5, 0.75, 1)],
                   "photon scattering angle θ (degrees)", "(dσ/dΩ) / rₑ²"))
for i, (k, s, color, dash) in enumerate([(0, "→ 0 (Thomson)", INK, ""), (1.295, "= 1.3 (662 keV)", RED, "8 4"),
                                         (10, "= 10 (5.1 MeV)", BLUE, "2 3")]):
    out.append(R.curve(lambda v: klein_nishina(v, k), range(0, 181, 3), color, dash))
    out += [line([(440, 44 + 19 * i), (468, 44 + 19 * i)], color, dash),
            text(474, 48 + 19 * i, f'ω/m {s}')]
save(out, 660, 315)
