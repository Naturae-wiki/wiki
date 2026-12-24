"""The seven electric dipole components of the hydrogen H-alpha line.

Left: fine-structure levels of n = 2 and n = 3 (not to scale) and the seven allowed arrows.
Right: position of each component from the first-order fine-structure formula, with an intensity
proportional to (2j+1) A, for equally populated upper sublevels.
Used by content/atomic-molecular-optical-physics/radiation-matter-interaction/selection-rules.md.
Run: python figures/atomic-molecular-optical-physics/radiation-matter-interaction/h-alpha-components.py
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


MC2A4_GHZ = 510998.95 / 137.035999**4 / 4.135667696e-6  # m c^2 alpha^4 / h in GHz
RATE = {"s": 6.317e6, "p": 2.2461e7, "d": 6.4686e7}  # 3s-2p, 3p-2s, 3d-2p total rates, 1/s
L = {"s": 0, "p": 1, "d": 2}
# upper (letter, 2j), lower (letter, 2j), fraction of the line strength of the multiplet
LINES = [(("s", 1), ("p", 1), 1 / 3), (("s", 1), ("p", 3), 2 / 3),
         (("p", 1), ("s", 1), 1 / 3), (("p", 3), ("s", 1), 2 / 3),
         (("d", 3), ("p", 1), 5 / 15), (("d", 3), ("p", 3), 1 / 15), (("d", 5), ("p", 3), 9 / 15)]
STYLE = {"s": (GREEN, "2 3"), "p": (BLUE, "7 4"), "d": (RED, "")}


def shift(n, twoj):
    return -MC2A4_GHZ / (2 * n**3) * (2 / (twoj + 1) - 3 / (4 * n))


# --- left: levels and arrows ---
COL = {"s": 75, "p": 175, "d": 275}
YUP = {("s", 1): 70, ("p", 1): 70, ("p", 3): 54, ("d", 3): 54, ("d", 5): 38}
YLO = {("s", 1): 262, ("p", 1): 262, ("p", 3): 232}
HALF = {0: "½", 1: "3/2", 2: "5/2"}
for levels in (YUP, YLO):
    for (l, tj), y in levels.items():
        line(f"M{COL[l] - 26} {y}h52", INK, 2)
        text(COL[l] + 37, y + 4, HALF[(tj - 1) // 2], size=10)
for l in "spd":
    text(COL[l], 18, l, "middle")
text(10, 58, 'n = 3')
text(10, 251, 'n = 2')
# start and end offsets along the bars, one pair for each line
OFF = [(-6, -20), (12, -12), (-14, -6), (2, 14), (-14, 20), (0, 8), (14, 22)]
for (up, lo, _), (a, b) in zip(LINES, OFF):
    x1, y1, x2, y2 = COL[up[0]] + a, YUP[up] + 2, COL[lo[0]] + b, YLO[lo] - 2
    color, dash = STYLE[up[0]]
    line(f"M{x1} {y1}L{x2} {y2}", color, 1.6, dash)
    d = np.array([x2 - x1, y2 - y1]) / np.hypot(x2 - x1, y2 - y1)
    p, q = np.array([-d[1], d[0]]), np.array([x2, y2])
    pts = [q, q - 9 * d + 3.5 * p, q - 9 * d - 3.5 * p]
    OUT.append(f'<polygon points="{" ".join(f"{u:.1f},{v:.1f}" for u, v in pts)}" fill="{color}"/>')
text(175, 296, "levels not to scale; labels give j", "middle", size=11)

# --- right: stick spectrum ---
ax = Axes((410, 30, 660, 262), (-4, 14), (0, 1.15), [(v, str(v).replace("-", "−")) for v in range(-4, 15, 4)],
          [(0, "0"), (0.5, "0.5"), (1, "1")], "frequency from the Bohr line (GHz)", "relative intensity")
sticks = []
for up, lo, frac in LINES:
    sticks.append((shift(3, up[1]) - shift(2, lo[1]), 2 * (2 * L[up[0]] + 1) * RATE[up[0]] * frac, up, lo))
top = max(s[1] for s in sticks)
base = {}
for f, i, up, lo in sorted(sticks, key=lambda s: -s[1]):
    key = round(f, 2)
    y0 = base.get(key, 0)
    color, dash = STYLE[up[0]]
    line(f"M{ax.x(f):.1f} {ax.y(y0):.1f}V{ax.y(y0 + i / top):.1f}", color, 4, dash)
    base[key] = y0 + i / top
    print(f"{f:7.3f} GHz  {i / top:.3f}", up, lo)
text(ax.x(2.6), ax.y(1.03), "3d 5/2 → 2p 3/2", color=RED, size=11)
text(ax.x(13.6), ax.y(0.83), "3d 3/2 → 2p ½", "end", RED, 11)
for k, (l, s) in enumerate([("d", "from 3d"), ("p", "from 3p"), ("s", "from 3s")]):
    line(f"M{ax.x(4.6):.1f} {146 + 17 * k}h26", STYLE[l][0], 3, STYLE[l][1])
    text(ax.x(4.6) + 32, 150 + 17 * k, s, size=11)
save(680, 306)
