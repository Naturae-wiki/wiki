"""Linear matter power spectrum today and the correlation function that corresponds to it.

Left: P(k) for H0 = 70 km/s/Mpc, Omega_m = 0.31, Omega_b h^2 = 0.0224, n_s = 0.965 and
A_s = 2.1e-9, with the transfer function of Eisenstein and Hu (1998), against the primordial
shape k^n_s that would result without the radiation era. Right: r^2 times the correlation function
xi(r), the Fourier transform of P(k), with the bump left by sound waves in the early plasma.
Used by content/cosmology/large-scale-structure/matter-power-spectrum.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/cosmology/large-scale-structure/power-spectrum-and-correlation-function.py
"""
from math import e, exp, log, pi, sin, sqrt
from math import log10
from pathlib import Path

W, H = 680, 330
INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"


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

h, OM, NS, AS, D = 0.70, 0.31, 0.965, 2.1e-9, 0.785   # D: linear growth factor today
WM, WB = OM * h * h, 0.0224


def transfer_function():
    """Eisenstein & Hu, ApJ 496, 605 (1998), eqs. 2-24, with baryon acoustic oscillations."""
    t, fb = 2.7255 / 2.7, WB / WM
    z_eq, k_eq = 2.5e4 * WM / t**4, 0.0746 * WM / t**2
    b1 = 0.313 * WM**-0.419 * (1 + 0.607 * WM**0.674)
    z_d = 1291 * WM**0.251 / (1 + 0.659 * WM**0.828) * (1 + b1 * WB ** (0.238 * WM**0.223))
    r_d, r_eq = (31.5 * WB / t**4 * 1e3 / z for z in (z_d, z_eq))
    s = 2 / (3 * k_eq) * sqrt(6 / r_eq) * log((sqrt(1 + r_d) + sqrt(r_d + r_eq)) / (1 + sqrt(r_eq)))
    k_silk = 1.6 * WB**0.52 * WM**0.73 * (1 + (10.4 * WM) ** -0.95)
    a1 = (46.9 * WM) ** 0.670 * (1 + (32.1 * WM) ** -0.532)
    a2 = (12 * WM) ** 0.424 * (1 + (45 * WM) ** -0.582)
    a_c = a1**-fb * a2 ** -(fb**3)
    b_c = 1 / (1 + 0.944 / (1 + (458 * WM) ** -0.708) * ((1 - fb) ** ((0.395 * WM) ** -0.0266) - 1))
    y = (1 + z_eq) / (1 + z_d)
    g = y * (-6 * sqrt(1 + y) + (2 + 3 * y) * log((sqrt(1 + y) + 1) / (sqrt(1 + y) - 1)))
    a_b = 2.07 * k_eq * s * (1 + r_d) ** -0.75 * g
    b_b = 0.5 + fb + (3 - 2 * fb) * sqrt((17.2 * WM) ** 2 + 1)
    b_node = 8.41 * WM**0.435

    def t0(k, a, b):
        q = k / (13.41 * k_eq)
        c = 14.2 / a + 386 / (1 + 69.9 * q**1.08)
        return log(e + 1.8 * b * q) / (log(e + 1.8 * b * q) + c * q * q)

    def t_total(k):
        f = 1 / (1 + (k * s / 5.4) ** 4)
        cold = f * t0(k, 1, b_c) + (1 - f) * t0(k, a_c, b_c)
        x = k * s / (1 + (b_node / (k * s)) ** 3) ** (1 / 3)
        baryons = (t0(k, 1, 1) / (1 + (k * s / 5.2) ** 2)
                   + a_b / (1 + (b_b / (k * s)) ** 3) * exp(-((k / k_silk) ** 1.4))) * sin(x) / x
        return fb * baryons + (1 - fb) * cold
    return t_total


T = transfer_function()


def power(k, t):
    """P(k) in Mpc^3 for a transfer function value t."""
    zeta2 = 2 * pi**2 / k**3 * AS * (k / 0.05) ** (NS - 1)
    return (0.4 * (299792.458 / (100 * h) * k) ** 2 * D * t / OM) ** 2 * zeta2


def xi(r):
    """Correlation function: integral of k^3 P/(2 pi^2) sin(kr)/(kr) over ln k, softly cut at 1 Mpc."""
    return 0.002 * sum(k**3 * p * sin(k * r) / (k * r) for k, p in GRID)


GRID = [(k, power(k, T(k)) / (2 * pi**2) * exp(-k * k)) for k in (exp(-10 + 0.002 * i) for i in range(5700))]

p = Plot((66, 34, 320, 280), (3e-4, 3), (10, 3e5), xlog=True, ylog=True)
K_EQ = 0.0111
out.append(f'<path d="M{p.x(K_EQ):.1f} 34V280" stroke="{INK}" stroke-dasharray="2 4"/>')
ks = [10 ** (-3.5 + i / 25) for i in range(100)]
p.curve([(k, power(k, 1)) for k in ks if power(k, 1) < 3e5], BLUE, "8 4")
p.curve([(k, power(k, T(k))) for k in ks if k < 3 and power(k, T(k)) > 10], RED, "", 2.5)
p.axes({1e-3: "0.001", 1e-2: "0.01", 0.1: "0.1", 1: "1"}, {10: "10", 100: "10²", 1e3: "10³", 1e4: "10⁴", 1e5: "10⁵"},
       "wavenumber k (Mpc⁻¹)", "P(k) (Mpc³)", 44)
text(66, 18, "(a) Matter power spectrum today")
text(p.x(0.0014), p.y(1.3e5), "primordial", "middle", BLUE)
text(p.x(0.17), p.y(2.4e4), "with transfer", "start", RED)
text(p.x(0.17), p.y(1.2e4), "function", "start", RED)
text(p.x(K_EQ) + 5, p.y(16), "horizon at equality", "start")

q = Plot((410, 34, 664, 280), (20, 200), (-20, 100))
out.append(f'<path d="M410 {q.y(0):.1f}H664" stroke="{INK}" stroke-opacity="0.4"/>')
pts = [(r, r * r * xi(r)) for r in range(20, 201, 3)]
q.curve(pts, RED, "", 2.5)
q.axes({v: str(v) for v in (50, 100, 150, 200)}, {v: str(v) for v in (0, 20, 40, 60, 80, 100)},
       "separation r (Mpc)", "r² ξ(r) (Mpc²)", 36)
text(410, 18, "(b) Correlation function")
top = max((v, r) for r, v in pts if r > 120)
out.append(f'<path d="M{q.x(top[1]):.1f} {q.y(top[0] + 22):.1f}V{q.y(top[0] + 4):.1f}l-4 -7m4 7l4 -7" '
           f'fill="none" stroke="{INK}"/>')
text(q.x(top[1]), q.y(top[0] + 25), "acoustic bump", "middle")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
