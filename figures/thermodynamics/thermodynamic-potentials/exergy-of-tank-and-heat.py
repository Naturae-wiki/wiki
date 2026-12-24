"""Exergy of a tank of compressed air, and of heat and of a hot body.

Left: reversible isothermal expansion of 1 m3 of air from 10 bar to the 1 bar of the atmosphere:
the area above the atmospheric line is the exergy. Right: exergy divided by energy, for heat from
a source at fixed T and for a body of constant heat capacity that cools from T to T0 = 300 K.
Used by content/thermodynamics/thermodynamic-potentials/availability-and-maximum-work.md.
Run: python figures/thermodynamics/thermodynamic-potentials/exergy-of-tank-and-heat.py
"""
from math import exp, log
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


T0 = 300
a = Axes((52, 312, 34, 262), (0, 11), (0, 11))
curve = [(v, 10 / v) for v in (exp(log(10) * i / 40) for i in range(41))]
a.plot(curve + [(1, 1)], "none", 0, fill=BLUE, opacity=0.25)
a.plot([(1, 1), (10, 1), (10, 0), (1, 0)], "none", 0, fill=OCHRE, opacity=0.35)
a.frame([1, 5, 10], [1, 5, 10], "volume of the air (m³)", "pressure (bar)", 34)
a.plot([(1, 0), (1, 10)], INK, 1)
a.plot([(10, 0), (10, 1)], INK, 1)
a.plot([(0, 1), (11, 1)], OCHRE, 1.5, "6 4")
a.plot(curve, BLUE, 2.2)
dot(*a.at(1, 10))
dot(*a.at(10, 1), hollow=True)
useful = 1e5 * (10 * log(10) - 9) / 1e6
x, y = a.at(1.3, 10)
text(x + 6, y + 4, "full tank, 10 bar, 300 K")
x, y = a.at(3.1, 5)
text(x, y, "useful work", color=BLUE)
text(x, y + 16, f"= exergy = {useful:.2f} MJ", color=BLUE)
x, y = a.at(4.2, 0.5)
text(x + 12, y + 4, "spent on the air: 0.90 MJ", "middle", size=11)
x, y = a.at(10, 1)
text(x + 6, y - 14, "dead state", "end")
text(52, 18, "Compressed air at constant temperature")

b = Axes((402, 645, 34, 262), (300, 1000), (0, 0.8))
b.frame([300, 500, 700, 900], [0, 0.2, 0.4, 0.6, 0.8], "temperature T (K)", "exergy / energy", 34)
heat = lambda T: 1 - T0 / T
body = lambda T: 1 - T0 * log(T / T0) / (T - T0) if T > T0 else 0
b.plot([(T, heat(T)) for T in grid(300, 1000, 35)], RED, 2.2)
b.plot([(T, body(T)) for T in grid(300, 1000, 35)], GREEN, 2.2, "7 4")
dot(*b.at(600, heat(600)), RED)
dot(*b.at(330, heat(330)), RED)
dot(*b.at(350, body(350)), GREEN, hollow=True)
x, y = b.at(600, heat(600))
text(x - 6, y - 10, "fixed source", "end", RED)
x, y = b.at(700, body(700))
text(b.x1, y + 34, "body cooling to 300 K", "end", GREEN)
text(402, 18, "Heat, environment at 300 K")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
