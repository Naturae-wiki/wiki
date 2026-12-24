"""Chemical potential of water near its freezing and boiling points, relative to pure liquid water at the
same temperature, for pure water and for a solution with 1 mol of solute particles per kg of water.
Used by content/thermodynamics/open-and-chemical-systems/colligative-properties.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/open-and-chemical-systems/solvent-chemical-potential-shifts.py
"""
from math import hypot, log
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 310


class Plot:
    """One panel: maps data to pixels and collects SVG elements."""

    def __init__(self, x0, x1, y0, y1, xr, yr):
        self.box, self.xr, self.yr = (x0, x1, y0, y1), xr, yr  # y0 is the bottom pixel row
        self.out = [f'<path d="M{x0} {y1}V{y0}H{x1}" fill="none" stroke="{INK}"/>']

    def x(self, v):
        x0, x1, *_ = self.box
        return x0 + (v - self.xr[0]) / (self.xr[1] - self.xr[0]) * (x1 - x0)

    def y(self, v):
        *_, y0, y1 = self.box
        return y0 - (v - self.yr[0]) / (self.yr[1] - self.yr[0]) * (y0 - y1)

    def pts(self, data):
        return " ".join(f"{self.x(a):.1f},{self.y(b):.1f}" for a, b in data)

    def line(self, data, color=INK, dash="", width=2):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.out.append(f'<polyline points="{self.pts(data)}" fill="none" stroke="{color}" '
                        f'stroke-width="{width}"{d}/>')

    def area(self, data, color, opacity=0.15):
        self.out.append(f'<polygon points="{self.pts(data)}" fill="{color}" fill-opacity="{opacity}"/>')

    def dot(self, a, b, color=INK):
        self.out.append(f'<circle cx="{self.x(a):.1f}" cy="{self.y(b):.1f}" r="4" fill="{color}"/>')

    def arrow(self, a, b, color=INK, dash=""):
        """Arrow from data point a to data point b."""
        x1, y1, x2, y2 = self.x(a[0]), self.y(a[1]), self.x(b[0]), self.y(b[1])
        n = hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / n, (y2 - y1) / n
        bx, by = x2 - 8 * ux, y2 - 8 * uy
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx:.1f} {by:.1f}" stroke="{color}" stroke-width="1.5"{d}/>')
        self.out.append(f'<path d="M{x2:.1f} {y2:.1f}L{bx - 4 * uy:.1f} {by + 4 * ux:.1f}'
                        f'L{bx + 4 * uy:.1f} {by - 4 * ux:.1f}z" fill="{color}"/>')

    def text(self, a, b, s, color=INK, anchor="start", dx=0, dy=0):
        self.out.append(f'<text x="{self.x(a) + dx:.1f}" y="{self.y(b) + dy:.1f}" fill="{color}" '
                        f'text-anchor="{anchor}">{s}</text>')

    def axes(self, xt, yt, xlabel, ylabel, title="", gap=36):
        """Ticks as (value, label) pairs, axis labels and a title."""
        x0, x1, y0, y1 = self.box
        for v, s in xt:
            self.out.append(f'<path d="M{self.x(v):.1f} {y0}v4" stroke="{INK}"/>')
            self.text(v, self.yr[0], s, anchor="middle", dy=17)
        for v, s in yt:
            self.out.append(f'<path d="M{x0} {self.y(v):.1f}h-4" stroke="{INK}"/>')
            self.text(self.xr[0], v, s, anchor="end", dx=-7, dy=4)
        self.out.append(f'<text x="{(x0 + x1) / 2:.0f}" y="{y0 + 36}" text-anchor="middle">{xlabel}</text>')
        self.out.append(f'<text transform="translate({x0 - gap} {(y0 + y1) / 2:.0f}) rotate(-90)" '
                        f'text-anchor="middle">{ylabel}</text>')
        self.out.append(f'<text x="{(x0 + x1) / 2:.0f}" y="{y1 - 12}" text-anchor="middle" '
                        f'font-weight="bold">{title}</text>')


def same(values):
    """Tick labels equal to the values."""
    return [(v, f"{v:g}".replace("-", "−")) for v in values]


def grid(a, b, n):
    return [a + (b - a) * i / n for i in range(n + 1)]


R, M = 8.314462, 0.018015        # J/(mol K), kg/mol
TF, LF = 273.15, 6010.0          # melting of ice: K, J/mol
TB, LV = 373.15, 40660.0         # boiling at 1 atm
drop = {T: -R * T * M for T in (TF, TB)}  # lowering for 1 mol/kg, J/mol
KF, KB = R * TF**2 * M / LF, R * TB**2 * M / LV

P = Plot(62, 316, 252, 34, (-3, 1), (-80, 30))
P.line([(-3, 0), (1, 0)], INK)
P.line([(-3, drop[TF]), (1, drop[TF])], RED, "7 4")
P.line([(-3, -3 * LF / TF), (1, LF / TF)], BLUE, "10 3 2 3")
P.arrow((0, -1), (0, drop[TF]))
P.text(0, -23, "41", dx=6)
P.line([(-KF, drop[TF]), (-KF, -80)], INK, "2 3", 1)
P.dot(0, 0)
P.dot(-KF, drop[TF], RED)
P.text(-2.95, 0, "pure liquid", dy=-7)
P.text(0.95, drop[TF], "solution", RED, anchor="end", dy=16)
P.text(-1.9, -20, "ice", BLUE, anchor="end")
P.text(-KF, -72, f"−{KF:.2f} K", dx=6)
P.axes(same((-3, -2, -1, 0, 1)), same(range(-80, 21, 20)), "temperature minus 273.15 K", "chemical potential (J/mol)",
       "Freezing", 44)

Q = Plot(386, 640, 252, 34, (-1, 3), (-80, 30))
Q.line([(-1, 0), (3, 0)], INK)
Q.line([(-1, drop[TB]), (3, drop[TB])], RED, "7 4")
Q.line([(-30 * TB / LV, 30), (80 * TB / LV, -80)], BLUE, "10 3 2 3")
Q.arrow((0, -1), (0, drop[TB]))
Q.text(0, -34, "56", anchor="end", dx=-6)
Q.line([(KB, drop[TB]), (KB, -80)], INK, "2 3", 1)
Q.dot(0, 0)
Q.dot(KB, drop[TB], RED)
Q.text(2.95, 0, "pure liquid", anchor="end", dy=-7)
Q.text(2.95, drop[TB], "solution", RED, anchor="end", dy=-7)
Q.text(-0.1, 20, "steam", BLUE)
Q.text(KB, -72, f"+{KB:.2f} K", anchor="end", dx=-5)
Q.axes(same((-1, 0, 1, 2, 3)), same(range(-80, 21, 20)), "temperature minus 373.15 K", "", "Boiling")

body = "\n".join(P.out + Q.out)
Path(__file__).with_suffix(".svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
    f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">\n{body}\n</svg>\n',
    encoding="utf-8")
