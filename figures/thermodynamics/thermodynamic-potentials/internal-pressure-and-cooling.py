"""The internal pressure of CO2 (van der Waals), and the cooling in a free expansion.

Left: pressure against temperature at the fixed volume of 1 L/mol. The tangent meets T = 0 at
minus (dU/dV)_T. Right: molar internal energy against volume on two isotherms; a free expansion
from 1 to 2 L is a horizontal step from the 300 K curve to a colder one.
Used by content/thermodynamics/thermodynamic-potentials/energy-equation.md.
Run: python figures/thermodynamics/thermodynamic-potentials/internal-pressure-and-cooling.py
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


def grid(a, b, n):
    return [a + (b - a) * i / n for i in range(n + 1)]


R, A, B, CV = 8.314, 0.364, 4.27e-5, 28.5      # SI units, per mole
VOL = 1e-3                                     # 1 L/mol
a = Axes((52, 305, 34, 262), (0, 350), (-6, 30))
p = lambda T: (R * T / (VOL - B) - A / VOL ** 2) / 1e5
a.frame([0, 100, 200, 300], [0, 10, 20, 30], "temperature T (K)", "pressure p (bar)", 34)
a.plot([(0, 0), (350, 0)], INK, 0.8)
a.plot([(0, 0), (350, R * 350 / VOL / 1e5)], OCHRE, 1.8, "2 4")
a.plot([(0, p(0)), (250, p(250))], BLUE, 1.6, "7 4")
a.plot([(250, p(250)), (350, p(350))], BLUE, 2.6)
dot(*a.at(300, p(300)), BLUE)
dot(*a.at(0, p(0)), BLUE, hollow=True)
x, y = a.at(0, p(0))
text(x + 10, y + 6, f"\u2212(∂U/∂V)<tspan font-size=\"9\" dy=\"3\">T</tspan>"
     f"<tspan dy=\"-3\"> = \u2212{-p(0):.1f} bar</tspan>", color=BLUE)
x, y = a.at(215, R * 215 / VOL / 1e5)
text(x - 10, y - 6, "ideal gas", "end", OCHRE)
x, y = a.at(255, p(220))
text(x - 2, y + 18, "CO₂", color=BLUE)
text(52, 18, "Constant volume, 1 L per mole")

b = Axes((402, 645, 34, 262), (0, 4), (-1000, 0))
b.frame([0, 1, 2, 3, 4], [-1000, -750, -500, -250, 0], "molar volume (L/mol)",
        "molar energy U (J/mol, shifted)", 46)
DT = A / CV * (1 / 1e-3 - 1 / 2e-3)
u = lambda v, dT: -CV * dT - A / (v * 1e-3)
b.plot([(v, u(v, 0)) for v in grid(0.4, 4, 45)], RED, 2.2)
b.plot([(v, u(v, DT)) for v in grid(0.5, 4, 45)], BLUE, 2.2, "7 4")
b.plot([(1, u(1, 0)), (1.93, u(1, 0))], INK, 1.8)
x, y = b.at(1.93, u(1, 0))
line([(x - 7, y - 4), (x, y), (x - 7, y + 4)], INK, 1.8)
dot(*b.at(1, u(1, 0)), RED)
dot(*b.at(2, u(2, DT)), BLUE, hollow=True)
x, y = b.at(3.95, u(3.95, 0))
text(x, y - 9, "300 K", "end", RED)
x, y = b.at(3.95, u(3.95, DT))
text(x, y + 20, f"{300 - DT:.1f} K", "end", BLUE)
x, y = b.at(2.15, u(2, DT))
text(x, y + 28, "same U, larger V", size=11)
text(402, 18, "Free expansion of CO₂")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
