"""Optical Bloch equations of a two-level atom with spontaneous emission only (gamma = Gamma/2).

Left: excited population on resonance from the ground state, for three Rabi frequencies.
Right: steady-state population against detuning for three saturation parameters; the horizontal bars are
the full widths Gamma sqrt(1 + s0). Used by
content/atomic-molecular-optical-physics/radiation-matter-interaction/optical-bloch-equations.md.
Run: python figures/.../radiation-matter-interaction/driven-damped-two-level-atom.py  (needs scipy)
"""
from pathlib import Path

import numpy as np
from scipy.linalg import expm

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


def excited(rabi, times, detuning=0.0, g=0.5):
    """Excited population from the Bloch equations for (u, v, w), in units Gamma = 1."""
    m = np.array([[-g, detuning, 0], [-detuning, -g, -rabi], [0, rabi, -1]])
    steady = np.linalg.solve(m, [0, 0, 1])
    start = np.array([0, 0, -1]) - steady
    return [(1 + (steady + expm(m * t) @ start)[2]) / 2 for t in times]


ax = Axes((56, 40, 320, 252), (0, 6), (0, 0.85), [(v, str(v)) for v in range(7)],
          [(v, f"{v:g}") for v in (0, 0.2, 0.4, 0.5, 0.6, 0.8)], 'Γt', "excited population")
line(f"M56 {ax.y(0.5):.1f}H320", INK, 0.8, "2 4")
t = np.linspace(0, 6, 121)
for k, (o, color, dash) in enumerate(((5, RED, ""), (1, BLUE, "7 4"), (0.3, GREEN, "2 3"))):
    ax.curve(t, excited(o, t), color, dash)
    line(f"M{56 + 92 * k} 18h24", color, 2, dash)
    text(84 + 92 * k, 22, f'Ω = {o} Γ', color=color)

ax = Axes((400, 40, 660, 252), (-6, 6), (0, 0.55), [(v, str(v).replace("-", "−")) for v in (-6, -4, -2, 0, 2, 4, 6)],
          [(v, f"{v:g}") for v in (0, 0.1, 0.2, 0.3, 0.4, 0.5)], 'detuning Δ / Γ',
          "steady excited population")
line(f"M400 {ax.y(0.5):.1f}H660", INK, 0.8, "2 4")
d = np.linspace(-6, 6, 145)
for k, (s0, color, dash) in enumerate(((10, RED, ""), (1, BLUE, "7 4"), (0.1, GREEN, "2 3"))):
    s = s0 / (1 + 4 * d**2)
    ax.curve(d, s / 2 / (1 + s), color, dash)
    y, hw = ax.y(s0 / 4 / (1 + s0)), np.sqrt(1 + s0) / 2
    a, b = ax.x(-hw), ax.x(hw)
    line(f"M{a:.1f} {y:.1f}H{b:.1f}", color, 1)
    line(f"M{404 + 88 * k} 18h24", color, 2, dash)
    text(432 + 88 * k, 22, f's₀ = {s0}', color=color)
save(680, 300)
