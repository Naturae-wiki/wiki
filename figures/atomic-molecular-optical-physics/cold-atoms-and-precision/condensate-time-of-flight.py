"""Time-of-flight signature of a trapped rubidium-87 condensate.

500 000 atoms, trap frequencies 200, 200 and 20 Hz. Left: column density after 20 ms of free
expansion along a tightly confined direction, for three temperatures (ideal-gas condensate
number, Thomas-Fermi condensate, ideal Bose thermal cloud). Right: ratio of radial to axial size
during the expansion, from the Castin-Dum scaling equations and for a classical gas. Used by
content/atomic-molecular-optical-physics/cold-atoms-and-precision/bose-einstein-condensates.md.
Run: python figures/atomic-molecular-optical-physics/cold-atoms-and-precision/condensate-time-of-flight.py
"""
from pathlib import Path

import numpy as np
from scipy.constants import hbar, k
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import zeta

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

M, A = 1.443161e-25, 5.3e-9
N, WR, WZ = 5e5, 2 * np.pi * 200, 2 * np.pi * 20
WB = (WR * WR * WZ)**(1 / 3)
G = 4 * np.pi * hbar**2 * A / M
TC = hbar * WB / k * (N / zeta(3))**(1 / 3)


def bose(s, z):
    """Bose function g_s(z), sum of z^j / j^s."""
    j = np.arange(1, 4001)
    return (np.asarray(z)[..., None]**j / j**s).sum(-1)


def rhs(_, y):
    """Scaling equations of a Thomas-Fermi condensate released from the trap."""
    br, bz, vr, vz = y
    return vr, vz, WR**2 / (br**3 * bz), WZ**2 / (br * bz)**2


SCALE = solve_ivp(rhs, (0, 0.05), (1, 1, 0, 0), rtol=1e-9, atol=1e-11, dense_output=True).sol


def column(x, t_rel, t):
    """Column density at distance x (radial) from the centre, in 1/m^2."""
    temp = t_rel * TC
    fug = 1.0 if t_rel < 1 else brentq(lambda z: bose(3, z) - zeta(3) / t_rel**3, 0.01, 1)
    lam = 2 * np.pi * hbar / np.sqrt(2 * np.pi * M * k * temp)
    s0, st = [np.sqrt(k * temp / M * np.array([1 / w**2 + tt**2 for w in (WR, WR, WZ)])) for tt in (0, t)]
    dens = np.sqrt(2 * np.pi) * st[1] / lam**3 * np.prod(s0 / st) * bose(2, fug * np.exp(-x**2 / (2 * st[0]**2)))
    if t_rel < 1:
        n0 = N * (1 - t_rel**3)
        mu = hbar * WB / 2 * (15 * n0 * A * np.sqrt(M * WB / hbar))**0.4
        br, bz = SCALE(t)[:2]
        r = br * np.sqrt(2 * mu / M) / WR
        dens = dens + 4 / 3 * mu / G / (br**2 * bz) * r * np.clip(1 - x**2 / r**2, 0, None)**1.5
    return dens


ax = Axes((58, 40, 328, 262), (-300, 300), (0, 70), [(v, str(v).replace("-", "−")) for v in (-300, -150, 0, 150, 300)],
          [(v, str(v)) for v in (0, 20, 40, 60)], "distance from centre (μm)", "atoms per μm²")
x = np.linspace(-300, 300, 151)
for n, (t_rel, color, dash) in enumerate(((0.5, RED, ""), (0.8, BLUE, "7 4"), (1.1, GREEN, "2 3"))):
    y = column(x * 1e-6, t_rel, 0.02) * 1e-12
    print(t_rel, "peak", y.max(), "per um^2")
    ax.curve(x, y, color, dash)
    line(f"M{58 + 96 * n} 18h24", color, 2, dash)
    text(87 + 96 * n, 22, f"{t_rel:g} Tc", color=color)

ax = Axes((412, 40, 660, 262), (0, 40), (0, 3), [(v, str(v)) for v in (0, 10, 20, 30, 40)],
          [(v, str(v)) for v in (0, 1, 2, 3)], "time after release (ms)", "radial size / axial size")
t = np.linspace(0, 40, 81)
b = SCALE(t * 1e-3)
line(f"M412 {ax.y(1):.1f}H660", INK, 0.7)
ax.curve(t, b[0] / b[1] * WZ / WR, RED)
ax.curve(t, WZ / WR * np.sqrt((1 + (WR * t * 1e-3)**2) / (1 + (WZ * t * 1e-3)**2)), GREEN, "2 3")
line("M420 18h24", RED, 2)
text(449, 22, "condensate", color=RED)
line("M538 18h24", GREEN, 2, "2 3")
text(567, 22, "thermal gas", color=GREEN)
save(680, 306)
