"""Acoustic oscillations of the photon-baryon fluid and the angular spectrum they produce.

Left: effective temperature Theta + phi/c^2 at last scattering, in units of phi/c^2 (negative in
a potential well, so compression in a well is negative here), against wavenumber, from the
constant-potential oscillator: -R + (1/3 + R) cos(k r_s), without damping, for R = 0 and R = 0.62.
What is drawn is its square, the contribution to the temperature variance.
Right: temperature spectrum D_l = l(l+1)C_l/2pi for H0 = 70 km/s/Mpc, Omega_m h^2 = 0.1519,
flat, n_s = 0.965, A_s = 2.1e-9, tau = 0.054, with Omega_b h^2 = 0.0224 and with half the baryons.
These values were computed with the public code CAMB (https://camb.info) and are tabulated below;
shaded: the cosmic variance sqrt(2/(2l + 1)).
Used by content/cosmology/large-scale-structure/cmb-anisotropies.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/cosmology/large-scale-structure/acoustic-oscillations-and-angular-spectrum.py
"""
from math import cos, pi, sqrt
from math import log10
from pathlib import Path

W, H = 680, 330
INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"


class Plot:
    """A small plotting frame: data ranges xr, yr drawn in the pixel box (left, top, right, bottom)."""

    def __init__(self, box, xr, yr, xlog=False, ylog=False):
        self.box, self.xr, self.yr, self.xlog, self.ylog = box, xr, yr, xlog, ylog

    def x(self, v):
        f, (a, b) = (log10 if self.xlog else float), self.xr
        return self.box[0] + (f(v) - f(a)) / (f(b) - f(a)) * (self.box[2] - self.box[0])

    def y(self, v):
        f, (a, b) = (log10 if self.ylog else float), self.yr
        return self.box[3] - (f(v) - f(a)) / (f(b) - f(a)) * (self.box[3] - self.box[1])

    def axes(self, xt, yt, xlab, ylab, ypad=40):
        """Axes with ticks given as {value: label}, and axis titles."""
        l, t, r, b = self.box
        d = f"M{l} {t}V{b}H{r}" + "".join(f"M{self.x(v):.1f} {b}v4" for v in xt)
        d += "".join(f"M{l} {self.y(v):.1f}h-4" for v in yt)
        out.append(f'<path d="{d}" fill="none" stroke="{INK}"/>')
        for v, s in xt.items():
            text(self.x(v), b + 18, s, "middle")
        for v, s in yt.items():
            text(l - 7, self.y(v) + 4.5, s, "end")
        text((l + r) / 2, b + 37, xlab, "middle")
        out.append(f'<text transform="translate({l - ypad} {(t + b) / 2:.0f}) rotate(-90)" '
                   f'text-anchor="middle">{ylab}</text>')

    def curve(self, pts, color=INK, dash="", width=2):
        p = " ".join(f"{self.x(a):.1f},{self.y(b):.1f}" for a, b in pts)
        style = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{style}/>')


def text(x, y, s, anchor="start", color=INK):
    fill = "" if color == INK else f' fill="{color}"'
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}"{fill}>{s}</text>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}" '
       f'stroke-linejoin="round">']

# (l, D_l in microkelvin squared, the same with half the baryon density)
CAMB = [
    (2, 1029, 1025), (3, 974, 975), (4, 921, 925), (5, 881, 887), (7, 837, 839),
    (10, 820, 814), (14, 840, 823), (20, 904, 873), (28, 1018, 963), (38, 1182, 1090),
    (50, 1403, 1255), (65, 1716, 1488), (80, 2078, 1761), (100, 2643, 2199), (125, 3454, 2846),
    (150, 4278, 3510), (175, 4981, 4063), (195, 5359, 4341), (210, 5497, 4424), (220, 5513, 4415),
    (230, 5467, 4353), (245, 5287, 4171), (265, 4861, 3795), (290, 4121, 3203), (315, 3296, 2617),
    (340, 2547, 2169), (365, 1996, 1939), (390, 1709, 1941), (415, 1680, 2120), (440, 1844, 2382),
    (465, 2098, 2621), (490, 2339, 2756), (515, 2481, 2741), (540, 2488, 2585), (565, 2369, 2340),
    (590, 2174, 2082), (615, 1971, 1882), (640, 1825, 1785), (665, 1783, 1806), (690, 1856, 1917),
    (715, 2019, 2069), (740, 2223, 2199), (765, 2403, 2258), (790, 2504, 2214), (815, 2491, 2069),
    (840, 2356, 1847), (865, 2122, 1591), (890, 1832, 1350), (915, 1538, 1160), (940, 1289, 1044),
    (965, 1119, 1001), (990, 1038, 1013), (1000, 1029, 1027), (1050, 1114, 1096), (1100, 1217, 1044),
    (1150, 1155, 867), (1200, 953, 688), (1250, 770, 607), (1300, 720, 610), (1350, 774, 614),
    (1400, 814, 556), (1450, 756, 451), (1500, 613, 354), (1550, 471, 301), (1600, 395, 285),
    (1650, 387, 274), (1700, 395, 247), (1750, 375, 209), (1800, 324, 174), (1850, 269, 154),
    (1900, 238, 143), (1950, 232, 133), (2000, 231, 117), (2050, 216, 98), (2100, 186, 82),
    (2150, 153, 71), (2200, 129, 64), (2250, 117, 58), (2300, 113, 52), (2350, 106, 45),
    (2400, 95, 39), (2450, 82, 34), (2500, 72, 31),
]


p = Plot((58, 34, 318, 280), (0, 4), (0, 2.8))
R = 0.62


def variance(x, r):
    """Square of the effective temperature, for x = k r_s / pi."""
    return (-r + (1 / 3 + r) * cos(pi * x)) ** 2


p.curve([(i / 40, variance(i / 40, 0)) for i in range(161)], BLUE, "7 4")
p.curve([(i / 40, variance(i / 40, R)) for i in range(161)], RED, "", 2.5)
p.axes({n: str(n) for n in range(5)}, {v: str(v) for v in (0, 1, 2)}, "k rₛ / π", "(ΔT/T)² in units of (φ/c²)²", 34)
text(58, 18, "(a) Snapshot of the sound waves")
text(p.x(1), p.y(2.57), "compressed", "middle", RED)
text(p.x(3), p.y(2.57), "compressed", "middle", RED)
text(p.x(2), p.y(0.55), "rarefied", "middle", RED)
text(p.x(2), p.y(1.3), "(dashed: no", "middle", BLUE)
text(p.x(2), p.y(1.12), "baryons)", "middle", BLUE)

q = Plot((412, 34, 664, 280), (2, 2500), (0, 6800), xlog=True)
up = [(l, d * (1 + sqrt(2 / (2 * l + 1)))) for l, d, _ in CAMB if l < 400]
low = [(l, d * (1 - sqrt(2 / (2 * l + 1)))) for l, d, _ in CAMB if l < 400]
out.append('<polygon points="' + " ".join(f"{q.x(a):.1f},{q.y(b):.1f}" for a, b in up + low[::-1])
           + f'" fill="{OCHRE}" fill-opacity="0.35"/>')
q.curve([(l, b) for l, _, b in CAMB], BLUE, "7 4", 1.5)
q.curve([(l, d) for l, d, _ in CAMB], RED, "", 2.5)
q.axes({2: "2", 10: "10", 100: "100", 1000: "1000"}, {v: str(v) for v in (0, 2000, 4000, 6000)},
       "multipole ℓ", "D (μK²)", 48)
text(412, 18, "(b) Angular power spectrum")
text(q.x(218), q.y(6050), "1", "middle")
text(q.x(529), q.y(3000), "2", "middle")
text(q.x(860), q.y(2700), "3", "middle")
text(q.x(2.5), q.y(3000), "cosmic", "start")
text(q.x(2.5), q.y(2550), "variance", "start")
text(q.x(2.5), q.y(5000), "dashed: half", "start", BLUE)
text(q.x(2.5), q.y(4550), "the baryons", "start", BLUE)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
