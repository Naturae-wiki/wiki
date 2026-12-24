"""Temperature-composition diagram of water and sodium chloride at one atmosphere, vapour left out.
Freezing points of the solution at 0, 5, 10, 15, 20 and 23.3 per cent by mass; eutectic at -21.1 C;
peritectic (hydrohalite, NaCl.2H2O, to NaCl) at 26.3 per cent and 0.1 C. F = C - P + 1.
Used by content/thermodynamics/thermodynamic-phase-transitions/gibbs-phase-rule.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/thermodynamic-phase-transitions/salt-water-phase-diagram.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="start", color=INK):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}">{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dashes}/>')


def curve(points, color=INK, width=2, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def mark(kind, x, y, color=INK):
    """Marker: circle, square, triangle, diamond or ring."""
    if kind in ("circle", "ring"):
        fill = color if kind == "circle" else "#fff"
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{fill}" stroke="{color}"/>')
        return
    r = {"square": "-4 -4h8v8h-8z", "triangle": "0 -5l5 9h-10z", "diamond": "0 -6l5 6l-5 6l-5 -6z"}[kind]
    out.append(f'<path d="M{x:.1f} {y:.1f}m{r}" fill="{color}"/>')


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s, i):
    """Italic symbol with an upright subscript."""
    return f'{it(s)}<tspan font-size="11" dy="3">{i}</tspan><tspan dy="-3">\u200b</tspan>'


def num(v):
    return f"{v:g}".replace("-", "−")


class Plot:
    """A pair of axes: data ranges mapped to a pixel box, with ticks and labels."""

    def __init__(self, box, xr, yr, xt, yt, xlab, ylab):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        path(f"M{self.x0} {self.y1}V{self.y0}H{self.x1}"
             + "".join(f"M{self.x(v):.1f} {self.y0}v4" for v in xt)
             + "".join(f"M{self.x0} {self.y(v):.1f}h-4" for v in yt))
        for v in xt:
            text(self.x(v), self.y0 + 17, num(v), "middle")
        for v in yt:
            text(self.x0 - 7, self.y(v) + 4, num(v), "end")
        text((self.x0 + self.x1) / 2, self.y0 + 38, xlab, "middle")
        out.append(f'<text transform="translate({self.x0 - 42} {(self.y0 + self.y1) / 2:.0f}) '
                   f'rotate(-90)" text-anchor="middle">{ylab}</text>')

    def x(self, v):
        return self.x0 + (v - self.xr[0]) / (self.xr[1] - self.xr[0]) * (self.x1 - self.x0)

    def y(self, v):
        return self.y0 - (v - self.yr[0]) / (self.yr[1] - self.yr[0]) * (self.y0 - self.y1)

    def p(self, v, w):
        return self.x(v), self.y(w)

    def curve(self, pts, *a):
        curve([self.p(*q) for q in pts], *a)



WT = (0, 5, 10, 15, 20, 23.3)
TF = (0, -3.05, -6.56, -10.88, -16.46, -21.1)
XE, TE, XP, TP = 23.3, -21.1, 26.3, 0.1
XL = 14.1   # solution in equilibrium with ice at -10 C: cubic through the points above

a = Plot((70, 640, 268, 16), (0, 32), (-30, 15), (0, 5, 10, 15, 20, 25, 30), (-30, -20, -10, 0, 10),
         "NaCl in the whole sample (per cent by mass)", "temperature (°C)")
a.curve(list(zip(WT, TF)), BLUE, 2.4)
a.curve([(XE, TE), (XP, TP), (26.5, 15)], RED, 2.4)
a.curve([(XP, TP), (32, TP)], RED, 1.5, "5 4")
a.curve([(0, TE), (32, TE)], INK, 2, "8 4")
a.curve([(0, -10), (XL, -10)], GREEN, 1.8, "3 3")
mark("ring", *a.p(0, -10), GREEN)
mark("ring", *a.p(XL, -10), GREEN)
mark("square", *a.p(10, -10), GREEN)
mark("diamond", *a.p(XE, TE), INK)
text(*a.p(10, 7), "solution", "middle")
text(*a.p(10, 4), f'{it("P")} = 1, {it("F′")} = 2', "middle")
text(*a.p(4.6, -14.5), "ice + solution", "middle")
text(*a.p(4.6, -17.5), f'{it("P")} = 2, {it("F′")} = 1', "middle")
text(*a.p(8, -26), f'ice + hydrohalite: {it("P")} = 2, {it("F′")} = 1', "middle")
text(*a.p(29.3, 9), "solution", "middle")
text(*a.p(29.3, 6), "+ NaCl", "middle")
text(*a.p(28.8, -9), "solution", "middle")
text(*a.p(28.8, -12), "+ hydrohalite", "middle")
text(a.x(XE) + 2, a.y(TE) + 19, f'eutectic, −21.1 °C: {it("P")} = 3, {it("F′")} = 0', "middle")
text(a.x(10), a.y(-10) + 18, "sample", "middle", GREEN)
text(a.x(XL) + 9, a.y(-10) + 4, "its solution, 14.1%", "start", GREEN)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
