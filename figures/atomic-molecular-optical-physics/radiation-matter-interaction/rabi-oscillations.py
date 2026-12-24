"""Rabi oscillations of a two-level atom without damping (rotating-wave approximation).

Left: excited-state probability against time for detunings 0, Omega and 2 Omega.
Right: against detuning, the largest probability ever reached (envelope) and the probability
after a pulse of length pi/Omega. Used by
content/atomic-molecular-optical-physics/radiation-matter-interaction/rabi-oscillations.md.
Run: python figures/atomic-molecular-optical-physics/radiation-matter-interaction/rabi-oscillations.py
"""
from pathlib import Path

import numpy as np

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


def prob(detuning, time):
    """Excited-state probability, both arguments in units set by Omega = 1."""
    w = np.sqrt(1 + detuning**2)
    return np.sin(w * time / 2)**2 / w**2


YT = [(v, f"{v:g}") for v in (0, 0.25, 0.5, 0.75, 1)]
ax = Axes((56, 40, 320, 252), (0, 4), (0, 1.0), [(v, s) for v, s in ((0, "0"), (1, "π"), (2, "2π"), (3, "3π"), (4, "4π"))],
          YT, 'Ωt', "probability of excited state")
t = np.linspace(0, 4, 161)
for k, (d, color, dash, s) in enumerate(((0, RED, "", "0"), (1, BLUE, "7 4", "Ω"), (2, GREEN, "2 3", "2Ω"))):
    ax.curve(t, prob(d, np.pi * t), color, dash)
    line(f"M{60 + 88 * k} 18h24", color, 2, dash)
    text(88 + 88 * k, 22, f'Δ = {s}', color=color)

ax = Axes((400, 40, 660, 252), (-5, 5), (0, 1.0), [(v, str(v).replace("-", "−")) for v in (-4, -2, 0, 2, 4)],
          YT, 'detuning Δ / Ω', "probability of excited state")
d = np.linspace(-5, 5, 201)
ax.curve(d, 1 / (1 + d**2), INK, "5 3", 1.5)
ax.curve(d, prob(d, np.pi), RED)
line("M404 18h24", INK, 1.5, "5 3")
text(432, 22, "largest value")
line("M532 18h24", RED, 2)
text(560, 22, 'after t = π/Ω', color=RED)
save(680, 300)
