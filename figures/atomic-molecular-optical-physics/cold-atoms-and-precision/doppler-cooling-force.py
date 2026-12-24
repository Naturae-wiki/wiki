"""Doppler cooling of a two-level atom by two weak counter-propagating beams.

Left: force of each beam and total force against velocity for detuning -Gamma/2 (weak light), and
the linear friction law. Right: steady temperature against the size of the red detuning.
Used by content/atomic-molecular-optical-physics/cold-atoms-and-precision/laser-cooling.md.
Run: python figures/atomic-molecular-optical-physics/cold-atoms-and-precision/doppler-cooling-force.py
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

DET = -0.5  # detuning in units of Gamma


def push(v):
    """Force of the beam moving towards +z, in units of hbar k (Gamma/2) s0; v in units of Gamma/k."""
    return 1 / (1 + 4 * (DET - v)**2)


ax = Axes((58, 58, 328, 262), (-3, 3), (-1, 1), [(v, str(v).replace("-", "−")) for v in range(-3, 4)],
          [(v, f"{v:g}".replace("-", "−")) for v in (-1, -0.5, 0, 0.5, 1)],
          "velocity v / (Γ/k)", "force / (ħk Γs₀/2)")
line(f"M58 {ax.y(0):.1f}H328M{ax.x(0):.1f} 58V262", INK, 0.6)
v = np.linspace(-3, 3, 121)
ax.curve(v, push(v), BLUE, "7 4", 1.6)
ax.curve(v, -push(-v), GREEN, "2 3", 1.6)
ax.curve(v, push(v) - push(-v), RED, "", 2.2)
slope = 8 * DET / (1 + 4 * DET**2)**2
lin = np.array([-0.45, 0.45])
ax.curve(lin, 2 * slope * lin, INK, "", 1)
line("M58 18h24", RED, 2.2)
text(87, 22, "total", color=RED)
line("M132 18h24", BLUE, 1.6, "7 4")
text(161, 22, "beam towards +z", color=BLUE)
line("M132 38h24", GREEN, 1.6, "2 3")
text(161, 42, "beam towards −z", color=GREEN)
line("M58 38h24", INK, 1)
text(87, 42, "−βv")

ax = Axes((412, 58, 660, 262), (0, 3), (0, 2), [(v, f"{v:g}") for v in (0, 0.5, 1, 1.5, 2, 2.5, 3)],
          [(v, f"{v:g}") for v in (0, 0.5, 1, 1.5, 2)],
          "red detuning |Δ| / Γ", "kʙT / ħΓ")
d = np.linspace(0.066, 3, 160)
ax.curve(d, (1 / (2 * d) + 2 * d) / 4, RED)
line(f"M412 {ax.y(0.5):.1f}H660", INK, 1, "5 3")
OUT.append(f'<circle cx="{ax.x(0.5):.1f}" cy="{ax.y(0.5):.1f}" r="4.5" fill="{BLUE}"/>')
text(ax.x(0.5) - 6, ax.y(0.5) + 20, "minimum ħΓ/2 at |Δ| = Γ/2", color=BLUE)
save(680, 306)
