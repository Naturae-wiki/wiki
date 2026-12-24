"""Absolute entropy of nitrogen at atmospheric pressure, built up from calorimetry.

Slopes come from integrating C_p/T, jumps from L/T at the transitions. The totals at the ends of
each stretch are the calorimetric values used in the page; between them the curve is interpolated
(T^3 law below 10 K, a power law in the first solid, constant C_p in the later phases).
Used by content/thermodynamics/thermodynamic-potentials/third-law.md.
Run: python figures/thermodynamics/thermodynamic-potentials/nitrogen-entropy-ladder.py
"""
from math import log
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="start", color=INK, size=12, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}"{extra}>{s}</text>')


def line(pts, color=INK, width=1.0, dash="", fill="none", opacity=1):
    """Polyline through pixel points; filled when fill is a colour."""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    o = f' fill-opacity="{opacity}"' if fill != "none" else ""
    out.append(f'<polyline points="{p}" fill="{fill}"{o} stroke="{color}" stroke-width="{width}"{d}/>')


def dot(x, y, color=INK, hollow=False):
    fill = "#fff" if hollow else color
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{fill}" stroke="{color}" '
               f'stroke-width="1.5"/>')


class Axes:
    """Rectangular plot: data ranges mapped on a pixel box."""

    def __init__(self, box, xr, yr):
        self.x0, self.x1, self.ytop, self.ybot = box
        self.xr, self.yr = xr, yr

    def at(self, x, y):
        (a, b), (c, d) = self.xr, self.yr
        return (self.x0 + (x - a) / (b - a) * (self.x1 - self.x0),
                self.ybot - (y - c) / (d - c) * (self.ybot - self.ytop))

    def frame(self, xt, yt, xlabel, ylabel, yoff=40):
        line([(self.x0, self.ytop), (self.x0, self.ybot), (self.x1, self.ybot)])
        for t in xt:
            x = self.at(t, self.yr[0])[0]
            line([(x, self.ybot), (x, self.ybot + 4)])
            text(x, self.ybot + 17, f"{t:g}".replace("-", "\u2212"), "middle")
        for t in yt:
            y = self.at(self.xr[0], t)[1]
            line([(self.x0 - 4, y), (self.x0, y)])
            text(self.x0 - 7, y + 4, f"{t:g}".replace("-", "\u2212"), "end")
        text((self.x0 + self.x1) / 2, self.ybot + 37, xlabel, "middle")
        cx, cy = self.x0 - yoff, (self.ytop + self.ybot) / 2
        text(cx, cy, ylabel, "middle", extra=f' transform="rotate(-90 {cx:.1f} {cy:.1f})"')

    def plot(self, pts, *a, **k):
        line([self.at(x, y) for x, y in pts], *a, **k)


def grid(a, b, n):
    return [a + (b - a) * i / n for i in range(n + 1)]


# Entropy increments in J/(mol K): stretch or jump, in order.
S10, SOLID1, TR, SOLID2, FUS, LIQ, VAP, GAS = 1.92, 25.25, 6.43, 23.38, 11.42, 11.41, 72.13, 39.20
T1, T2, T3, T4 = 35.61, 63.14, 77.32, 298.15

a = Axes((62, 640, 20, 262), (0, 310), (0, 200))
a.frame([0, 50, 100, 150, 200, 250, 300], [0, 50, 100, 150, 200], "temperature (K)",
        "molar entropy, J/(mol K)", 42)


def stretch(ta, tb, sa, ds, color, n=12, power=None):
    """Curve of entropy from (ta, sa), rising by ds up to tb."""
    pts = []
    for T in grid(ta, tb, n):
        f = log(T / ta) / log(tb / ta) if power is None else None
        pts.append((T, sa + ds * f if power is None else (sa + ds) * (T / tb) ** power))
    a.plot(pts, color, 2.6)


def jump(T, sa, ds):
    a.plot([(T, sa), (T, sa + ds)], RED, 2.2, "4 3")


s = 0
stretch(1e-3, 10, 0, S10, BLUE, 6, power=3)
s += S10
stretch(10, T1, s, SOLID1, BLUE, 10, power=log((s + SOLID1) / s) / log(T1 / 10))
s += SOLID1
jump(T1, s, TR)
s += TR
stretch(T1, T2, s, SOLID2, BLUE)
s += SOLID2
jump(T2, s, FUS)
s += FUS
stretch(T2, T3, s, LIQ, GREEN, 5)
s += LIQ
jump(T3, s, VAP)
mid = s + VAP / 2
s += VAP
stretch(T3, T4, s, GAS, OCHRE, 20)
s += GAS
dot(*a.at(T4, s), OCHRE)
dot(*a.at(0, 0), BLUE)
x, y = a.at(T4, s)
text(x, y + 24, f"{s:.0f} at 298 K", "end")
x, y = a.at(T3, mid)
text(x + 10, y + 4, "boiling, +72.1", color=RED)
x, y = a.at(T2, 62.7)
text(x + 24, y + 4, "melting, +11.4", color=RED)
line([(x + 4, y), (x + 20, y)], RED)
x, y = a.at(T1, 30.4)
text(x + 24, y + 4, "change of crystal form, +6.4", color=RED)
line([(x + 4, y), (x + 20, y)], RED)
x, y = a.at(24, 40)
text(x, y - 6, "solid", "middle", BLUE)
x, y = a.at(66, 78)
text(x - 4, y - 6, "liquid", "end", GREEN)
x, y = a.at(180, 172)
text(x, y - 12, "gas", "middle", OCHRE)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
