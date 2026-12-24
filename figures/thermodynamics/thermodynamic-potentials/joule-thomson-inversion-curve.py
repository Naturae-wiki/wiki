"""Curves of constant enthalpy and the inversion curve of nitrogen, van der Waals model.

Each thin curve joins states with the same molar enthalpy, labelled by its temperature at zero
pressure. The inversion curve joins their maxima: inside it throttling cools, outside it warms.
Used by content/thermodynamics/thermodynamic-potentials/joule-thomson-effect.md.
Run: python figures/thermodynamics/thermodynamic-potentials/joule-thomson-inversion-curve.py
"""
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


R, A, B = 8.314, 0.137, 3.87e-5      # SI units, per mole
CV = 2.5 * R                         # diatomic gas


def isenthalp(T_low, p_max):
    """(p in MPa, T in K) along the curve with enthalpy 3.5 R T_low, p rising from zero."""
    h, pts, v = 3.5 * R * T_low, [], 1.0
    while v > 1.02 * B:
        T = (h + 2 * A / v) / (CV + R * v / (v - B))
        p = (R * T / (v - B) - A / v ** 2) / 1e6
        if p > p_max:
            break
        if not pts or abs(p - pts[-1][0]) > 1.2:
            pts.append((p, T))
        v *= 0.995
    return pts


a = Axes((60, 520, 20, 262), (0, 45), (100, 900))
# Inversion curve: T = T_i (1 - B/v)^2 with T_i = 2A/(RB).
inv = []
for i in range(61):
    x = i / 90                       # x = B/v from 0 to 2/3
    T = 2 * A / (R * B) * (1 - x) ** 2
    inv.append(((R * T * x / (B * (1 - x)) - A * x * x / B ** 2) / 1e6, T))
inv = [q for q in inv if q[0] >= 0]
a.plot(inv, "none", 0, fill=BLUE, opacity=0.13)
a.frame([0, 10, 20, 30, 40], [100, 300, 500, 700, 900], "pressure (MPa)", "temperature (K)", 42)
for T_low in (200, 263.5, 400, 500, 650, 800):
    pts = isenthalp(T_low, 45)
    a.plot(pts, INK, 1.8 if T_low == 263.5 else 1)
a.plot(inv, RED, 2.4, "8 4")
curve = isenthalp(263.5, 45)
hot = min(curve, key=lambda q: abs(q[0] - 20))
dot(*a.at(20, 300), BLUE)
dot(*a.at(0.1, 263.5), BLUE, hollow=True)
x, y = a.at(20, 300)
text(x + 6, y - 8, "start: 300 K", color=BLUE)
x, y = a.at(0.1, 263.5)
text(x + 8, y - 11, "end: 264 K", color=BLUE)
x, y = a.at(4.5, 490)
text(x, y + 14, "cools", color=BLUE, size=14)
x, y = a.at(36, 570)
text(x, y, "warms", color=RED, size=14)
text(530, 60, "dashed: inversion", color=RED)
text(530, 76, "curve", color=RED)
text(530, 104, "thin: constant")
text(530, 120, "enthalpy")
text(530, 148, "arrow: throttling")
text(530, 164, "goes to the left")
line([(626, 180), (560, 180)], INK, 1.6)
line([(567, 176), (560, 180), (567, 184)], INK, 1.6)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
