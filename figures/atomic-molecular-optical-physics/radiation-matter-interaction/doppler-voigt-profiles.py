"""Doppler and Voigt profiles of the sodium D2 line (one hyperfine component, optically thin).

Left: linear scale, Doppler profiles at 300 K and 500 K, normalized to the same area. Right:
logarithmic scale at 300 K, each curve divided by the Doppler peak: Gaussian, natural Lorentzian
and their convolution, the Voigt profile. Used by content/
atomic-molecular-optical-physics/radiation-matter-interaction/doppler-and-collisional-broadening.md.
Run: python figures/.../radiation-matter-interaction/doppler-voigt-profiles.py  (needs scipy)
"""
from pathlib import Path

import numpy as np
from scipy.constants import atomic_mass, c, k as k_B
from scipy.special import voigt_profile

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
OUT = []


def text(x, y, s, anchor="start", color=INK, size=12, box=0):
    """Label; box > 0 puts a white rectangle of that width behind it."""
    if box:
        x0 = x - {"start": 0, "middle": box / 2, "end": box}[anchor] - 2
        OUT.append(f'<rect x="{x0:.1f}" y="{y - size:.1f}" width="{box + 4}" height="{size + 4}" fill="#fff"/>')
    OUT.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" font-size="{size}">{s}</text>')


def line(d, color=INK, width=1.0, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    OUT.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>')


class Axes:
    """A plot frame: maps data to pixels and draws the axes with their ticks."""

    def __init__(self, box, xlim, ylim, xticks, yticks, xlabel, ylabel):
        self.box, self.xlim, self.ylim = box, xlim, ylim
        left, top, right, bottom = box
        line(f"M{left} {top}V{bottom}H{right}")
        for v, s in xticks:
            line(f"M{self.x(v):.1f} {bottom}v4")
            text(self.x(v), bottom + 17, s, "middle")
        for v, s in yticks:
            line(f"M{left} {self.y(v):.1f}h-4")
            text(left - 7, self.y(v) + 4, s, "end")
        text((left + right) / 2, bottom + 36, xlabel, "middle")
        OUT.append(f'<text transform="translate({left - 42} {(top + bottom) / 2:.0f}) rotate(-90)" '
                   f'text-anchor="middle">{ylabel}</text>')

    def x(self, v):
        return self.box[0] + (v - self.xlim[0]) / (self.xlim[1] - self.xlim[0]) * (self.box[2] - self.box[0])

    def y(self, v):
        return self.box[3] - (v - self.ylim[0]) / (self.ylim[1] - self.ylim[0]) * (self.box[3] - self.box[1])

    def curve(self, xs, ys, color, dash="", width=2):
        line("M" + "L".join(f"{self.x(a):.1f} {self.y(b):.1f}" for a, b in zip(xs, ys)), color, width, dash)


def save(w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
            'stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *OUT, "</svg>"]) + "\n", encoding="utf-8")


NU0 = 5.08849e14           # Hz, sodium D2
MASS = 22.98977 * atomic_mass
NATURAL = 9.832e-3         # GHz, natural full width


def sigma(T):
    """Standard deviation of the Doppler profile in GHz."""
    return NU0 * np.sqrt(k_B * T / (MASS * c**2)) / 1e9


def gauss(x, s):
    return np.exp(-x**2 / (2 * s**2)) / (s * np.sqrt(2 * np.pi))


ax = Axes((58, 24, 320, 252), (-2.4, 2.4), (0, 0.8), [(v, str(v).replace("-", "−")) for v in (-2, -1, 0, 1, 2)],
          [(v, f"{v:g}") for v in (0, 0.2, 0.4, 0.6, 0.8)], 'ν − ν₀ (GHz)', "profile (1/GHz)")
x = np.linspace(-2.4, 2.4, 121)
for T, color, dash in ((300, BLUE, ""), (500, RED, "7 4")):
    s = sigma(T)
    ax.curve(x, gauss(x, s), color, dash)
    w = s * np.sqrt(8 * np.log(2))
    y = ax.y(gauss(0, s) / 2)
    a, b = ax.x(-w / 2), ax.x(w / 2)
    line(f"M{a:.1f} {y:.1f}H{b:.1f}M{a + 5:.1f} {y - 3:.1f}l-5 3l5 3M{b - 5:.1f} {y - 3:.1f}l5 3l-5 3", color)
    text(ax.x(0), y - 5 if T == 300 else y + 15, f"{w:.2f} GHz", "middle", color, box=58)
text(ax.x(0.72), 60, "300 K", color=BLUE)
text(ax.x(1.35), 150, "500 K", color=RED)

ax = Axes((400, 24, 660, 252), (0, 4), (-6, 2.2), [(v, str(v)) for v in range(5)],
          [(v, s) for v, s in ((2, "10²"), (0, "1"), (-2, "10⁻²"), (-4, "10⁻⁴"), (-6, "10⁻⁶"))],
          'ν − ν₀ (GHz)', "relative to Doppler peak")
s = sigma(300)
peak = gauss(0, s)
x = np.concatenate([np.linspace(0, 0.1, 25), np.linspace(0.12, 4, 90)])
g = np.log10(gauss(x, s) / peak)
ax.curve(x[g > -6], g[g > -6], BLUE)
ax.curve(x, np.log10(NATURAL / (2 * np.pi) / (x**2 + NATURAL**2 / 4) / peak), GREEN, "2 3")
ax.curve(x, np.log10(voigt_profile(x, s, NATURAL / 2) / peak), RED, "8 4", 2.4)
text(ax.x(0.35), 46, "natural (Lorentzian)", color=GREEN)
text(ax.x(1.42), 104, "Voigt", color=RED)
text(ax.x(2.8), 205, "Doppler only", color=BLUE)
save(680, 300)
