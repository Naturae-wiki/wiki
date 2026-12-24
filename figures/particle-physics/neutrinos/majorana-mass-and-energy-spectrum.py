"""Effective Majorana mass allowed by oscillation data, and electron spectra of xenon-136.

Left: range of m_bb = |sum U_ei^2 m_i| for all Majorana phases, against the lightest mass, at the
best-fit parameters of NuFIT 7.0 (arXiv:2612.27390, December 2026, fit "with ATM-IC23").
Right: summed kinetic energy of the two electrons in the two-neutrino decay (Coulomb factor
F proportional to E/p) and the line expected for the neutrinoless decay (height arbitrary).
Used by content/particle-physics/neutrinos/neutrinoless-double-beta-decay.md.
Run: python figures/particle-physics/neutrinos/majorana-mass-and-energy-spectrum.py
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

def terms(m0, normal):
    """The three contributions |U_ei|^2 m_i in meV, for a lightest mass m0 in eV."""
    if normal:
        s12, s13, m = 0.3039, 0.02240, (m0, sqrt(m0**2 + 7.451e-5), sqrt(m0**2 + 2.514e-3))
    else:
        s12, s13 = 0.3034, 0.02245
        m = (sqrt(m0**2 + 2.526e-3 - 7.438e-5), sqrt(m0**2 + 2.526e-3), m0)
    return [1e3 * w * x for w, x in zip(((1 - s13) * (1 - s12), (1 - s13) * s12, s13), m)]


high = lambda m0, o: sum(terms(m0, o))
low = lambda m0, o: max(2 * max(terms(m0, o)) - sum(terms(m0, o)), 1e-3)
L = Axes((64, 30, 316, 270), (1e-4, 0.3), (0.3, 300), logx=True, logy=True)
R = Axes((392, 30, 646, 270), (0, 2.8), (0, 1.15))
ms = [1e-4 * 3000 ** (i / 90) for i in range(91)]


def band(normal, color):
    pts = [(L.x(m), max(L.y(high(m, normal)), L.y0)) for m in ms]
    pts += [(L.x(m), min(max(L.y(low(m, normal)), L.y0), L.y1)) for m in reversed(ms)]
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{p}" fill="{color}" fill-opacity="0.25" stroke="{color}"/>'


out = [f'<rect x="{L.x0}" y="{L.y(122):.1f}" width="{L.x1 - L.x0}" height="{L.y(28) - L.y(122):.1f}" fill="{INK}" fill-opacity="0.12"/>',
       band(True, BLUE), band(False, RED),
       L.frame([(10.0**n, sup(n)) for n in range(-4, 0)], [(v, str(v)) for v in (1, 10, 100)],
               "lightest neutrino mass (eV)", "effective Majorana mass (meV)")]
for v in (28, 122):
    out.append(line([(L.x0, L.y(v)), (L.x1, L.y(v))], INK, "5 3", 1))
out.append(text(L.x(1.3e-4), L.y(78), "upper limit, xenon-136:", size=11))
out.append(text(L.x(1.3e-4), L.y(54), "between 28 and 122 meV", size=11))
out.append(text(L.x(1.3e-4), L.y(21), "inverted ordering", color=RED, size=11))
out.append(text(L.x(1.3e-4), L.y(2.1), "normal ordering", color=BLUE, size=11))
ME, Q = 0.510999, 2.458


def two_nu(kin):
    k = kin / ME
    return k * max(Q / ME - k, 0) ** 5 * (1 + 2 * k + 4 * k * k / 3 + k**3 / 3 + k**4 / 30)


ks = [Q * i / 80 for i in range(81)]
top = max(map(two_nu, ks))
out.append(R.frame([(v, f"{v:g}") for v in (0, 0.5, 1, 1.5, 2, 2.5)], [(0, "0"), (0.5, "0.5"), (1, "1")],
                   "summed electron energy (MeV)", "relative rate"))
out.append(R.curve(lambda k: two_nu(k) / top, ks, BLUE))
out.append(line([(R.x(Q), R.y(0)), (R.x(Q), R.y(0.6))], RED, width=3))
out.append(text(R.x(1.35), R.y(0.86), "with two neutrinos", color=BLUE))
out.append(text(R.x(2.75), R.y(0.7), "neutrinoless", "end", RED))
out.append(text(R.x(2.75), R.y(0.63), "2.458 MeV", "end", RED, 11))
save(out, 660, 315)
