"""Mass range of dark matter candidates, and why an oscillating light field counts as cold matter.

Left: approximate mass ranges, on a logarithmic scale in eV, of the candidates in the text, with
the lower limits for bosons (de Broglie wavelength below 1 kpc at 10 km/s) and for fermions
(Pauli principle in a dwarf galaxy, 0.1 solar masses per cubic parsec at 10 km/s), both computed here.
Right: numerical solution (Runge-Kutta) of phi'' + 3 H phi' + m^2 phi = 0 with H = 1/(2t), from
rest: the field, and its energy density times a^3, which becomes constant.
Used by content/cosmology/dark-matter-and-dark-energy/dark-matter-candidates.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/cosmology/dark-matter-and-dark-energy/candidate-masses-and-oscillating-field.py
"""
from math import pi
from math import log10
from pathlib import Path

W, H = 680, 340
INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"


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

PLANCK, C, EV = 6.62607015e-34, 2.99792458e8, 1.602176634e-19
PC, SUN = 3.0857e16, 1.98847e30
boson = PLANCK * C**2 / (1e4 * 1e3 * PC) / EV
fermion = (6 * pi**2 * (PLANCK / 2 / pi) ** 3 * 0.1 * SUN / PC**3 / (2 * 1e12)) ** 0.25 * C**2 / EV

p = Plot((22, 34, 372, 284), (1e-24, 1e58), (0, 5), xlog=True)
BARS = [("ultralight bosons", 1e-21, 1e-18, GREEN), ("axion", 1e-6, 1e-2, OCHRE),
        ("sterile neutrinos", 1e3, 1e5, BLUE), ("WIMPs", 1e9, 1e14, RED),
        ("primordial black holes", 5.6e49, 5.6e54, INK)]
out.append(f'<path d="M{p.x(boson):.1f} 52V284M{p.x(fermion):.1f} 52v24M{p.x(fermion):.1f} 112V284" '
           f'stroke="{INK}" stroke-dasharray="2 4"/>')
out.append(f'<path d="M{p.x(boson):.1f} 60h20m-6 -4l6 4l-6 4" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{p.x(fermion):.1f} 60h20m-6 -4l6 4l-6 4" fill="none" stroke="{INK}"/>')
text(p.x(boson) + 25, 64, "bosons")
text(p.x(fermion) + 25, 64, "fermions")
for i, (name, lo, hi, color) in enumerate(BARS):
    y = 88 + 41 * i
    out.append(f'<rect x="{p.x(lo):.1f}" y="{y}" width="{p.x(hi) - p.x(lo):.1f}" height="13" fill="{color}"/>')
    if i not in (1, 4):
        text(p.x(hi) + 7, y + 11, name, "start", color)
    else:
        text(p.x(lo) - 7, y + 11, name, "end", color)
out.append(f'<path d="M22 284H372' + "".join(f"M{p.x(10.0**n):.1f} 284v4" for n in range(-20, 60, 10))
           + f'" fill="none" stroke="{INK}"/>')
for n in range(-20, 60, 10):
    text(p.x(10.0**n), 302, str(n).replace("-", "−"), "middle")
text(197, 325, "log₁₀ of the mass in eV/c²", "middle")
text(22, 18, "(a) Candidates and lower limits")

q = Plot((440, 34, 664, 284), (0, 30), (-0.5, 1.2))


def rates(t, f, v):
    return v, -1.5 / t * v - f


t, f, v, dt = 1e-3, 1.0, 0.0, 0.01
field, density = [], []
for i in range(3000):
    if i % 25 == 0:
        field.append((t, f))
        density.append((t, (v * v + f * f) * t**1.5))
    k1 = rates(t, f, v)
    k2 = rates(t + dt / 2, f + dt / 2 * k1[0], v + dt / 2 * k1[1])
    k3 = rates(t + dt / 2, f + dt / 2 * k2[0], v + dt / 2 * k2[1])
    k4 = rates(t + dt, f + dt * k3[0], v + dt * k3[1])
    f += dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
    v += dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
    t += dt
out.append(f'<path d="M440 {q.y(0):.1f}H664" stroke="{INK}" stroke-opacity="0.4"/>')
q.curve(density, BLUE, "7 4")
q.curve(field, RED)
q.axes({n: str(n) for n in (0, 10, 20, 30)}, {-0.5: "−0.5", 0: "0", 0.5: "0.5", 1: "1"},
       "mass × time", "field / starting value", 40)
text(440, 18, "(b) A field starts to oscillate")
text(q.x(29), q.y(0.9), "density × a³", "end", BLUE)
text(q.x(29), q.y(0.2), "field", "end", RED)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
