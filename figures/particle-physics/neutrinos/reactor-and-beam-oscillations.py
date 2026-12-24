"""Three-flavour oscillation probabilities in vacuum.

Left: survival of 4 MeV reactor antineutrinos against distance. Right: muon neutrinos after 295 km
against energy: survival, and appearance as electron neutrinos.
Parameters: NuFIT 7.0 (arXiv:2612.27390, December 2026), normal ordering, fit "with ATM-IC23".
Used by content/particle-physics/neutrinos/neutrino-oscillations.md.
Run: python figures/particle-physics/neutrinos/reactor-and-beam-oscillations.py
"""

from math import cos, log10, pi, sin, sqrt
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


S12, S13, S23, DELTA = 0.3039, 0.02240, 0.480, 207 * pi / 180   # sin^2 of the angles, CP phase
M2 = (0.0, 7.451e-5, 2.514e-3)                                  # m_i^2 - m_1^2 in eV^2
K = 1.26693                                                     # 1/(4 hbar c) in GeV/(eV^2 km)


def mixing():
    s12, s13, s23 = sqrt(S12), sqrt(S13), sqrt(S23)
    c12, c13, c23 = sqrt(1 - S12), sqrt(1 - S13), sqrt(1 - S23)
    e = cos(DELTA) + 1j * sin(DELTA)
    return [[c12 * c13, s12 * c13, s13 / e],
            [-s12 * c23 - c12 * s23 * s13 * e, c12 * c23 - s12 * s23 * s13 * e, s23 * c13],
            [s12 * s23 - c12 * c23 * s13 * e, -c12 * s23 - s12 * c23 * s13 * e, c23 * c13]]


U = mixing()


def prob(a, b, km, gev):
    """Probability that flavour a is found as flavour b (0 = e, 1 = mu, 2 = tau)."""
    amp = 0
    for i in range(3):
        ph = 2 * K * M2[i] * km / gev
        amp += complex(U[a][i]).conjugate() * U[b][i] * (cos(ph) - 1j * sin(ph))
    return abs(amp) ** 2


L = Axes((56, 34, 316, 270), (0, 140), (0, 1))
R = Axes((402, 34, 646, 270), (0.2, 2), (0, 1))
yt = [(v, f"{v:g}") for v in (0, 0.25, 0.5, 0.75, 1)]
out = [L.frame([(v, str(v)) for v in (0, 35, 70, 105, 140)], yt, "distance (km)", "probability"),
       R.frame([(v, f"{v:g}") for v in (0.5, 1, 1.5, 2)], yt, "neutrino energy (GeV)", "probability")]
slow = lambda x: 1 - (1 - S13) ** 2 * 4 * S12 * (1 - S12) * sin(K * M2[1] * x / 0.004) ** 2 - 2 * S13 * (1 - S13)
out.append(L.curve(lambda x: prob(0, 0, x, 0.004), [i * 0.3 for i in range(467)], BLUE, width=1.3))
out.append(L.curve(slow, [i * 2 for i in range(71)], RED, "7 4"))
out.append(line([(L.x(52.5), L.y(0.25)), (L.x(52.5), L.y(0))], INK, "2 3", 1))
out.append(text(L.x(55), L.y(0.04), "JUNO, 52.5 km", size=11))
out.append(text(L.x(70), 20, "reactor antineutrinos, 4 MeV", "middle"))
es = [0.2 * 10 ** (i / 200) for i in range(201)]
out.append(R.curve(lambda e: prob(1, 1, 295, e), es, BLUE))
out.append(R.curve(lambda e: prob(1, 0, 295, e), es, RED, "7 4"))
out.append(text(R.x(1.1), 20, "muon neutrinos after 295 km", "middle"))
out.append(text(R.x(1.98), R.y(0.28), "found as muon neutrino", "end", BLUE, 11))
out.append(text(R.x(1.98), R.y(0.09), "found as electron neutrino", "end", RED, 11))
save(out, 660, 315)
