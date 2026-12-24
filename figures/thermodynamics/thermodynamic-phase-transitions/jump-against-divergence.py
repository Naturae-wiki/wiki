"""Left: heat capacity of a superconductor in the two-fluid model, C_s = 3 gamma T^3/Tc^2 below Tc and
C_n = gamma T above: a finite jump. Right: growth of the singular part of the heat capacity,
(|t|^-alpha - 1)/alpha with t = (T - Tc)/Tc, for three exponents, against the decades of approach.
Used by content/thermodynamics/thermodynamic-phase-transitions/ehrenfest-classification.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/thermodynamic-phase-transitions/jump-against-divergence.py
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



a = Plot((62, 300, 262, 42), (0, 1.5), (0, 3.3), (0, 0.5, 1, 1.5), (0, 1, 2, 3),
         f'temperature {it("T")} / {sub("T", "c")}', f'heat capacity {it("C")} / ({it("γ")}{sub("T", "c")})')
a.curve([(i / 20, 3 * (i / 20) ** 3) for i in range(21)], BLUE, 2.4)
a.curve([(1, 1), (1.5, 1.5)], RED, 2.4)
a.curve([(0, 0), (1, 1)], RED, 1.5, "5 4")
a.curve([(1, 1), (1, 3)], INK, 1.2, "2 3")
mark("circle", *a.p(1, 3), BLUE)
mark("circle", *a.p(1, 1), RED)
text(a.x(1.05), a.y(2) + 4, f'jump Δ{it("C")}')
text(a.x(0.83), a.y(2.3), "superconducting", "end", BLUE)
text(a.x(1.13), a.y(1) + 6, "normal", "start", RED)
text((a.x0 + a.x1) / 2, 20, "Ehrenfest second order: finite jump", "middle")

b = Plot((392, 640, 262, 42), (0, 6), (0, 34), (0, 1, 2, 3, 4, 5, 6), (0, 10, 20, 30),
         f'decades of approach, −log₁₀|{it("t")}|', "growth of the singular part")


def grow(alpha, d):
    """Singular part after d decades of approach; the logarithm is the limit alpha -> 0."""
    return d * log(10) if alpha == 0 else (10 ** (alpha * d) - 1) / alpha


ds = [i / 5 for i in range(31)]
b.curve([(d, grow(0.110, d)) for d in ds], RED, 2.4)
b.curve([(d, grow(0, d)) for d in ds], INK, 1.5, "2 3")
b.curve([(d, grow(-0.0127, d)) for d in ds], GREEN, 2.4, "8 4")
b.curve([(0, 0.35), (6, 0.35)], BLUE, 2.4)
text(b.x(4.35), b.y(24.5), f'liquid–gas, {it("α")} = 0.110', "end", RED)
text(b.x(6), b.y(16.6), "logarithm", "end")
text(b.x(6), b.y(4.4), f'helium, {it("α")} = −0.0127', "end", GREEN)
text(b.x(6), b.y(1.2), "finite jump: no growth", "end", BLUE)
text((b.x0 + b.x1) / 2, 20, "Growth on approaching the transition", "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
