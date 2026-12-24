"""Natural width of a spectral line: an exponentially decaying wave and its spectrum.

Left: field of a wave whose energy decays as exp(-t/tau), for lifetimes tau and 3 tau.
Right: the corresponding Lorentzian line shapes of equal area, with their full widths at half
maximum, gamma = 1/lifetime. Used by
content/atomic-molecular-optical-physics/radiation-matter-interaction/spectral-linewidths.md.
Run: python figures/atomic-molecular-optical-physics/radiation-matter-interaction/natural-linewidth.py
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


for k, (life, color, dash) in enumerate([(3.0, BLUE, "6 3"), (1.0, RED, "")]):
    top = 24 + 128 * k
    ax = Axes((56, top, 320, top + 100), (0, 6), (-1.15, 1.15),
              [(v, str(v)) for v in range(7)] if k else [], [(-1, "−1"), (0, "0"), (1, "1")],
              'time / τ' if k else "", "field")
    t = np.linspace(0, 6, 217)
    ax.curve(t, np.exp(-t / 2 / life) * np.cos(2 * np.pi * 3 * t), color, width=1.3)
    for s in (1, -1):
        ax.curve(t[::12], s * np.exp(-t[::12] / 2 / life), INK, "4 3", 1)
    text(318, top + 8, f'lifetime {"3" if k == 0 else ""}τ', "end", color)

ax = Axes((400, 24, 660, 252), (-3, 3), (0, 2.1), [(v, str(v).replace("-", "−")) for v in range(-3, 4)],
          [(v, str(v)) for v in (0, 1, 2)], 'detuning Δ τ', 'line shape g / τ')
d = np.linspace(-3, 3, 151)
for life, color, dash in [(3.0, BLUE, "6 3"), (1.0, RED, "")]:
    gam = 1 / life
    ax.curve(d, gam / 2 / np.pi / (d**2 + gam**2 / 4), color, dash)
    half = 1 / np.pi / gam
    x1, x2, y = ax.x(-gam / 2), ax.x(gam / 2), ax.y(half)
    line(f"M{x1:.1f} {y:.1f}H{x2:.1f}M{x1 + 5:.1f} {y - 3:.1f}l-5 3l5 3M{x2 - 5:.1f} {y - 3:.1f}l5 3l-5 3", INK)
    text(x2 + 8, y + 4, f'width {"1/(3τ)" if life == 3 else "1/τ"}', color=color)
save(680, 300)
