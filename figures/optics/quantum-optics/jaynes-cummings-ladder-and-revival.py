"""Jaynes-Cummings model: energy ladder on resonance and Rabi oscillations.

Left: bare states (dashed) and dressed states (solid) for the first three pairs, with the splitting
2 sqrt(n+1) hbar g drawn enlarged with respect to the spacing hbar omega. Right: probability of
finding the atom excited, against g t, for a cavity initially empty and for one in a coherent
state with 10 photons on average (collapse and revival).
Used by content/optics/quantum-optics/jaynes-cummings-model.md.

Run: python figures/optics/quantum-optics/jaynes-cummings-ladder-and-revival.py
"""
from math import cos, exp, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, size=13, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}"{extra}>{s}</text>')


class Plot:
    """A rectangular graph: pixel box (left, top, right, bottom) and data ranges."""

    def __init__(self, box, xr, yr):
        self.box, self.xr, self.yr = box, xr, yr

    def x(self, v):
        (l, _, r, _), (a, b) = self.box, self.xr
        return l + (v - a) / (b - a) * (r - l)

    def y(self, v):
        (_, t, _, b), (lo, hi) = self.box, self.yr
        return b - (v - lo) / (hi - lo) * (b - t)

    def axes(self, xt, yt, xlabel, ylabel, fx="{:g}", fy="{:g}", dx=36):
        l, t, r, b = self.box
        ticks = "".join(f"M{self.x(v):.1f} {b}v4" for v in xt)
        ticks += "".join(f"M{l} {self.y(v):.1f}h-4" for v in yt)
        out.append(f'<path d="M{l} {t}V{b}H{r}{ticks}" fill="none" stroke="{INK}"/>')
        for v in xt:
            text(self.x(v), b + 18, fx.format(v).replace("-", "−"), "middle")
        for v in yt:
            text(l - 7, self.y(v) + 4.5, fy.format(v).replace("-", "−"), "end")
        text((l + r) / 2, b + 38, xlabel, "middle")
        ym = (t + b) / 2
        if ylabel:
            text(l - dx, ym, ylabel, "middle", extra=f' transform="rotate(-90 {l - dx} {ym:.1f})"')

    def curve(self, pts, color, dash="", width=2):
        d = " ".join(f"{self.x(a):.1f},{self.y(b):.1f}" for a, b in pts)
        style = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(f'<polyline points="{d}" fill="none" stroke="{color}" '
                   f'stroke-width="{width}"{style}/>')


def key(x, y, s, color, dash=""):
    """Legend entry: a piece of line and its label."""
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{x} {y - 4.5}h28" stroke="{color}" stroke-width="2"{style}/>')
    text(x + 34, y, s)


def save(w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
            f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n",
                                                  encoding="utf-8")

def level(x, y, w, color=INK, dash=""):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{x:.1f} {y:.1f}h{w}" stroke="{color}" stroke-width="2"{style}/>')


STEP, HALF = 76, 15      # pixels: spacing of the pairs; half splitting of the first pair
Y0 = 262
level(112, Y0, 62)
text(182, Y0 + 5, "g, 0")
for n in range(3):
    y = Y0 - STEP * (n + 1)
    s = HALF * sqrt(n + 1)
    level(20, y, 50, INK, "4 3")
    level(216, y, 50, INK, "4 3")
    text(45, y - 7, f"e, {n}", "middle")
    text(241, y - 7, f"g, {n + 1}", "middle")
    level(112, y - s, 62, RED)
    level(112, y + s, 62, BLUE)
    out.append(f'<path d="M70 {y}L112 {y - s:.1f}M70 {y}L112 {y + s:.1f}M216 {y}L174 {y - s:.1f}'
               f'M216 {y}L174 {y + s:.1f}" stroke="{INK}" stroke-width="0.7" '
               f'stroke-dasharray="2 3"/>')
    out.append(f'<path d="M143 {y - s + 3:.1f}V{y + s - 3:.1f}" stroke="{INK}"/>')
    text(148, y + 4.5, "2g" if n == 0 else f"2g√{n + 1}")
text(143, 284, "atom and field coupled", "middle")

NBAR = 10
P = [exp(-NBAR)]
for n in range(1, 60):
    P.append(P[-1] * NBAR / n)


def excited(x):
    """Excitation probability at g t = x for a coherent field."""
    return 0.5 * (1 + sum(p * cos(2 * x * sqrt(n + 1)) for n, p in enumerate(P)))


p = Plot((345, 28, 640, 112), (0, 30), (0, 1))
p.axes((0, 10, 20, 30), (0, 1), "", "", dx=0)
p.curve([(i / 6, 0.5 * (1 + cos(i / 3))) for i in range(181)], BLUE, width=1.5)
text(345, 18, "atom excited: empty cavity")
q = Plot((345, 162, 640, 246), (0, 30), (0, 1))
q.axes((0, 10, 20, 30), (0, 1), "time, in units of 1/g", "", dx=0)
q.curve([(i / 9, excited(i / 9)) for i in range(271)], RED, width=1.5)
text(345, 152, "coherent field, 10 photons on average")
save(660, 292)
