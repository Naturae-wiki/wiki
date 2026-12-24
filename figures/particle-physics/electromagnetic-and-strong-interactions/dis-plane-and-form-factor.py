"""Kinematic plane of electron-proton scattering, and point-like against extended targets.

Left: Q^2 against the energy transfer nu for a 16 GeV electron beam on a proton at rest, with the
lines of constant x = Q^2 / (2 M nu), the edge of the resonance region W = 2 GeV and the limit
Q^2 = 4 E (E - nu) of backward scattering. Right: the squared dipole form factor
(1 + Q^2 / 0.71 GeV^2)^-4 that suppresses elastic scattering, against 1 for a point charge.
Used by content/particle-physics/electromagnetic-and-strong-interactions/deep-inelastic-scattering.md.
Run: python figures/particle-physics/electromagnetic-and-strong-interactions/dis-plane-and-form-factor.py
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


M, E = 0.93827, 16.0  # GeV
L = Axes((60, 30, 330, 270), (0, 16), (0, 30))
R = Axes((412, 30, 646, 270), (0, 10), (1e-5, 3), logy=True)
q2_max = lambda nu: 4 * E * (E - nu)
w2 = lambda nu: M * M + 2 * M * nu - 4  # Q^2 on the line W = 2 GeV
nus = [i / 20 for i in range(321)]
fan = [(nu, min(w2(nu), q2_max(nu))) for nu in nus if w2(nu) > 1 and min(w2(nu), q2_max(nu)) >= 1]
poly = " ".join(f"{L.x(a):.0f},{L.y(b):.0f}" for a, b in fan[::4] + [fan[-1]])
poly += f" {L.x(16 - 1 / 64):.0f},{L.y(1):.0f}"
out = [f'<polygon points="{poly}" fill="{BLUE}" fill-opacity="0.15"/>',
       L.frame([(v, str(v)) for v in (0, 4, 8, 12, 16)], [(v, str(v)) for v in (0, 10, 20, 30)],
               "energy transfer ν (GeV)", "Q² (GeV²)")]


def ray(x):
    """Straight line of constant x up to the kinematic limit."""
    end = 4 * E * E / (2 * M * x + 4 * E)
    return [(L.x(0), L.y(0)), (L.x(end), L.y(2 * M * x * end))]


out.append(line(ray(1), RED))
out.append(line(ray(0.5), INK, "2 3", 1.5))
out.append(line(ray(0.259), INK, "2 3", 1.5))
out.append(L.curve(w2, [nu for nu in nus if w2(nu) >= 0 and w2(nu) <= q2_max(nu)], BLUE, "8 4"))
out.append(L.curve(q2_max, nus, GREEN, "10 3 2 3"))
out.append(text(L.x(6.6), L.y(15.6), "elastic, x = 1", "end", RED))
out.append(text(L.x(11.4), L.y(16), "W = 2 GeV", "start", BLUE, 11))
out.append(text(L.x(7.2), L.y(6.3), "x = 0.5", "start", box=42, size=11))
out.append(text(L.x(12), L.y(4.1), "x = 0.26", "start", box=48, size=11))
out.append(text(L.x(15.6), L.y(8.4), "backward limit", "end", GREEN, 11))
out.append(f'<rect x="{L.x(8) - 5:.1f}" y="{L.y(3.889) - 5:.1f}" width="10" height="10" fill="{INK}"/>')
out.append(text(L.x(8) - 4, L.y(1.6), "example", size=11))
qs = [i / 10 for i in range(101)]
out.append(R.frame([(v, str(v)) for v in (0, 2, 4, 6, 8, 10)],
                   [(10**n, sup(n) if n else "1") for n in range(-5, 1)],
                   "Q² (GeV²)", "suppression factor"))
out.append(R.curve(lambda q: 1.0, qs, BLUE, "8 4"))
out.append(R.curve(lambda q: (1 + q / 0.71) ** -4, qs, RED))
out.append(text(R.x(9.8), R.y(1) + 18, "point-like target", "end", BLUE))
out.append(text(R.x(9.8), R.y(3e-3), "whole proton, elastic", "end", RED))
save(out, 660, 315)
