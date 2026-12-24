"""Van der Waals fluid at T = 0.9 Tc, in reduced units (energies per mole in units of p_c v_c).
Left: chemical potential along the isotherm against pressure; the curve crosses itself at the
coexistence pressure. Right: f(v) + p v at three pressures; the minima tie at coexistence.
Used by content/thermodynamics/thermodynamic-phase-transitions/maxwell-construction.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/thermodynamic-phase-transitions/maxwell-gibbs-loop.py
"""
from math import log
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



T = 0.9


def pres(v):
    return 8 * T / (3 * v - 1) - 3 / v ** 2


def f(v):
    """Molar Helmholtz free energy up to a function of temperature: -df/dv = pres."""
    return -8 * T / 3 * log(3 * v - 1) - 3 / v


def root(g, lo, hi):
    """Bisection for a sign change of g between lo and hi."""
    s = g(lo) > 0
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (g(m) > 0) == s else (lo, m)
    return (lo + hi) / 2


VA, VB = 0.7185972, 1.5285050   # the two extrema of the loop (spinodal points)


def ends(p):
    return root(lambda v: pres(v) - p, 0.4, VA), root(lambda v: pres(v) - p, VB, 60)


def mismatch(p):
    vl, vg = ends(p)
    return f(vl) + p * vl - f(vg) - p * vg


PV = root(mismatch, pres(VA) + 1e-6, pres(VB) - 1e-6)
VL, VG = ends(PV)
VM = root(lambda v: pres(v) - PV, VA, VB)
MU = f(VL) + PV * VL

a = Plot((72, 300, 262, 30), (0.40, 0.76), (-0.32, 0.18), (0.4, 0.5, 0.6, 0.7), (-0.3, -0.2, -0.1, 0, 0.1),
         f'pressure {it("p")} / {sub("p", "c")}', f'({it("μ")} − {sub("μ", "v")}) / ({sub("p", "c")}{sub("v", "c")})')


def loop(lo, hi, n):
    return [(pres(v), f(v) + pres(v) * v - MU) for v in (lo + (hi - lo) * i / n for i in range(n + 1))]


a.curve(loop(root(lambda v: pres(v) - 0.76, 0.4, VA), VL, 10), BLUE, 2.6)
a.curve(loop(VL, VA, 16), BLUE, 1.5, "7 3")
a.curve(loop(VA, VB, 30), INK, 1.5, "2 3")
a.curve(loop(VB, VG, 16), RED, 1.5, "7 3")
a.curve(loop(VG, root(lambda v: pres(v) - 0.535, VB, 60), 20), RED, 2.6)
mark("circle", *a.p(PV, 0))
text(a.x(PV) + 7, a.y(0) + 24, f'{sub("p", "v")} = {PV:.3f}')
text(a.x(0.592), a.y(-0.2), "vapour", "start", RED)
text(a.x(0.76), a.y(0.006), "liquid", "end", BLUE)
text(a.x(0.55), a.y(0.045), "unstable", "end")

b = Plot((402, 640, 262, 30), (0.5, 3.5), (-0.1, 0.1), (1, 2, 3), (-0.1, -0.05, 0, 0.05, 0.1),
         f'molar volume {it("v")} / {sub("v", "c")}', f'{it("f")} + {it("pv")}, shifted')


def well(p):
    """f + p v, minus its coexistence value, shifted so that all curves agree at VM."""
    pts = []
    for i in range(61):
        v = 0.5 + 0.05 * i
        g = f(v) + PV * v - MU + (p - PV) * (v - VM)
        if -0.1 <= g <= 0.1:
            pts.append((v, g))
    return pts


b.curve([(0.5, 0), (3.5, 0)], INK, 1, "2 3")
b.curve(well(0.70), BLUE, 1.6, "7 4")
b.curve(well(0.60), RED, 1.6, "2 3")
b.curve(well(PV), INK, 2.6)
mark("circle", *b.p(VL, 0), BLUE)
mark("circle", *b.p(VG, 0), RED)
text(b.x(VL) + 1, b.y(-0.043), sub("v", "l"), "middle", BLUE)
text(b.x(VG), b.y(0) + 19, sub("v", "g"), "middle", RED)
text(b.x(2.6), b.y(0.088), f'{it("p")} = 0.70', "end", BLUE)
text(b.x(3.5), b.y(0.02), sub("p", "v"), "end")
text(b.x(2.4), b.y(-0.085), f'{it("p")} = 0.60', "start", RED)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
