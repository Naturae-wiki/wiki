"""Left: Mayer function exp(-u/kT) - 1 for the Lennard-Jones potential of argon (epsilon/k = 119.8 K,
sigma = 0.3405 nm) at 100, 200 and 600 K. Right: (Z - 1) v against 1/v from the measured Z of air
in Wikipedia, "Compressibility factor": the intercept is B, the slope is C.
Used by content/thermodynamics/thermodynamic-phase-transitions/virial-equation-of-state.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/thermodynamic-phase-transitions/mayer-function-and-virial-fit.py
"""
from math import exp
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



a = Plot((62, 300, 262, 24), (0.25, 0.85), (-1.1, 2.5), (0.3, 0.4, 0.5, 0.6, 0.7, 0.8), (-1, 0, 1, 2),
         f'distance {it("r")} (nm)', f'exp(−{it("u")}/{sub("k", "B")}{it("T")}) − 1')


def mayer(r, t):
    s = (0.3405 / r) ** 6
    return exp(-4 * 119.8 * (s * s - s) / t) - 1


a.curve([(0.25, 0), (0.85, 0)], INK, 1)
rs = [0.25, 0.28] + [0.29 + 0.005 * i for i in range(34)] + [0.475 + 0.025 * i for i in range(16)]
for t, color, dash, r in ((100, BLUE, "", 0.44), (200, GREEN, "8 4", 0), (600, RED, "2 3", 0)):
    a.curve([(r, mayer(r, t)) for r in rs], color, 2.2, dash)
text(a.x(0.43), a.y(1.75), "100 K", "start", BLUE)
curve([(a.x(0.55), a.y(1.25)), (a.x(0.62), a.y(1.25))], GREEN, 2.2, "8 4")
text(a.x(0.64), a.y(1.25) + 4, "200 K", "start", GREEN)
curve([(a.x(0.55), a.y(0.95)), (a.x(0.62), a.y(0.95))], RED, 2.2, "2 3")
text(a.x(0.64), a.y(0.95) + 4, "600 K", "start", RED)
text(a.x(0.46), a.y(-0.55), f'core: −1, raises {it("B")}')
text(a.x(0.43), a.y(2.2), f'attraction: positive, lowers {it("B")}')

P = (10, 20, 40, 60, 80, 100, 150, 200)
Z = {200: (.9767, .9539, .9100, .8701, .8374, .8142, .8061, .8549),
     300: (.9974, .9950, .9917, .9901, .9903, .9930, 1.0074, 1.0326)}
b = Plot((402, 640, 262, 24), (0, 15), (-42, 8), (0, 5, 10, 15), (-40, -30, -20, -10, 0),
         f'density 1/{it("v")} (mol/L)', f'({it("Z")} − 1) {it("v")} (cm³/mol)')
b.curve([(0, 0), (15, 0)], INK, 1)
for t, color, kind, dash in ((200, BLUE, "circle", ""), (300, RED, "square", "8 4")):
    pts = []
    for p, z in zip(P, Z[t]):
        d = p * 1e5 / (z * 8.314 * t) / 1e3          # mol/L
        pts.append((d, (z - 1) / d * 1e3))           # cm3/mol
    fit = pts[:6]                                    # 10 to 100 bar
    mx, my = sum(q[0] for q in fit) / 6, sum(q[1] for q in fit) / 6
    c = sum((x - mx) * (y - my) for x, y in fit) / sum((x - mx) ** 2 for x, _ in fit)
    b0 = my - c * mx
    print(t, "K: B =", round(b0, 2), "cm3/mol, C =", round(c * 1e3), "cm6/mol2")
    end = 15 if t == 200 else 10
    b.curve([(0, b0), (end, b0 + c * end)], color, 1.6, dash)
    for q in pts:
        mark(kind, *b.p(*q), color)
text(b.x(8.3), b.y(-30), "200 K", "start", BLUE)
text(b.x(4.7), b.y(-9), "300 K", "start", RED)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
