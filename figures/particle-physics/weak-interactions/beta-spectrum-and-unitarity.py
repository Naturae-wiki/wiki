"""What Fermi's contact interaction predicts, and where it stops working.

Left: electron spectrum p E (E0 - E)^2 of neutron decay (Coulomb correction neglected), against
kinetic energy. Right: cross section of nu_mu e- -> mu- nu_e well above threshold, G^2 s / pi in
the contact theory and (G^2 s / pi) / (1 + s / M_W^2) with W exchange, against the largest value
2 pi / s allowed by unitarity for a contact (s-wave) reaction averaged over the electron spin.
Used by content/particle-physics/weak-interactions/fermi-theory.md.
Run: python figures/particle-physics/weak-interactions/beta-spectrum-and-unitarity.py
"""

from math import log10, pi, sqrt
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


ME, DELTA = 0.51100, 1.29333               # MeV: electron mass, neutron-proton mass difference
G, MW, HC2 = 1.16638e-5, 80.37, 3.89379e8  # GeV^-2, GeV, GeV^2 pb


def beta(kin):
    e = kin + ME
    return sqrt(max(e * e - ME * ME, 0)) * e * (DELTA - e) ** 2


END = DELTA - ME
kins = [END * i / 80 for i in range(81)]
top = max(map(beta, kins))
contact = lambda w: G * G * w * w / pi * HC2
exchange = lambda w: contact(w) / (1 + (w / MW) ** 2)
bound = lambda w: 2 * pi / (w * w) * HC2

L = Axes((62, 30, 310, 270), (0, 0.85), (0, 1.1))
R = Axes((402, 30, 646, 270), (10, 3000), (1, 1e5), logx=True, logy=True)
out = [L.frame([(v, f"{v:g}") for v in (0, 0.2, 0.4, 0.6, 0.8)], [(v, f"{v:g}") for v in (0, 0.5, 1)],
               "electron kinetic energy (MeV)", "relative rate per unit energy"),
       L.curve(lambda k: beta(k) / top, kins, RED)]
out.append(line([(L.x(END), L.y(0.02)), (L.x(END), L.y(0.55))], INK, "2 3", 1))
out.append(text(L.x(0.84), L.y(0.6), "end point 0.782", "end", size=11))
out.append(text(L.x(0.47), L.y(1.0), "n → p e⁻ ν̄ₑ", color=RED))
ws = [10 * 300 ** (i / 60) for i in range(61)]
out.append(R.frame([(10, "10"), (100, "100"), (1000, "1000")],
                   [(10**n, sup(n) if n > 1 else str(10**n)) for n in range(6)],
                   "centre-of-mass energy √s (GeV)", "cross section (pb)"))
out += [R.curve(contact, ws, RED), R.curve(exchange, ws, BLUE, "8 4"), R.curve(bound, ws, GREEN, "2 3")]
wc = sqrt(sqrt(2) * pi / G)
out.append(f'<circle cx="{R.x(wc):.1f}" cy="{R.y(contact(wc)):.1f}" r="4.5" fill="{INK}"/>')
out.append(text(R.x(wc) + 9, R.y(contact(wc)) + 4, "617 GeV", size=11))
out.append(text(R.x(1100), R.y(4.5e4), "contact", "end", RED))
out.append(text(R.x(2900), R.y(170), "W exchange", "end", BLUE))
out.append(text(R.x(110), R.y(2.6e4), "unitarity", "end", GREEN))
out.append(text(R.x(110), R.y(1.4e4), "limit", "end", GREEN))
save(out, 660, 315)
