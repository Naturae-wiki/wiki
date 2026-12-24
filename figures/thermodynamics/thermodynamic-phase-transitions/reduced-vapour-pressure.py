"""Vapour pressure at the triple, boiling (1 atm) and critical points of five simple fluids, and of
water at 50, 100, 200 C and its critical point. Left: ordinary units. Right: reduced units, where
the simple fluids fall on one line, ln p_r = A (1 - 1/T_r), with A = 5.33 fixed by argon alone.
Used by content/thermodynamics/thermodynamic-phase-transitions/law-of-corresponding-states.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/thermodynamic-phase-transitions/reduced-vapour-pressure.py
"""
from math import exp, log, log10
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



# Name: critical temperature (K), critical pressure (kPa), other points (K, kPa), colour, marker.
FLUIDS = {
    "N₂": (126.19, 3396, [(63.15, 12.52), (77.36, 101.325)], GREEN, "triangle"),
    "Ar": (150.69, 4863, [(83.81, 68.89), (87.30, 101.325)], INK, "circle"),
    "CH₄": (190.56, 4599, [(90.69, 11.70), (111.67, 101.325)], OCHRE, "square"),
    "Kr": (209.48, 5525, [(115.78, 73.0), (119.73, 101.325)], RED, "ring"),
    "Xe": (289.73, 5842, [(161.41, 81.8), (165.05, 101.325)], BLUE, "diamond"),
}
WATER = (647.1, 22064, [(323.15, 12.35), (373.12, 101.325), (473.15, 1555)])
A = log(4863 / 101.325) / (150.69 / 87.30 - 1)

a = Plot((62, 300, 262, 24), (50, 680), (0.8, 4.6), (100, 200, 300, 400, 500, 600), (1, 2, 3, 4),
         f'temperature {it("T")} (K)', f'log₁₀ of {it("p")} in kPa')
b = Plot((392, 640, 262, 24), (1, 2.25), (-3.6, 0), (1, 1.25, 1.5, 1.75, 2, 2.25), (-3, -2, -1, 0),
         f'inverse reduced temperature {sub("T", "c")} / {it("T")}', f'log₁₀ of {it("p")} / {sub("p", "c")}')
b.curve([(1, 0), (2.15, -A * 1.15 / log(10))], INK, 1.5)
for n, (tc, pc, pts, color, kind) in FLUIDS.items():
    t0 = pts[0][0]
    ts = [t0 + (tc - t0) * i / 16 for i in range(17)]
    a.curve([(t, log10(pc) + A * (1 - tc / t) / log(10)) for t in ts], color, 1.5)
    for t, p in pts + [(tc, pc)]:
        mark(kind, *a.p(t, log10(p)), color)
        mark(kind, *b.p(tc / t, log10(p / pc)), color)
tc, pc, pts = WATER
wat = pts + [(tc, pc)]
a.curve([(t, log10(p)) for t, p in wat], BLUE, 1.5, "5 4")
b.curve([(tc / t, log10(p / pc)) for t, p in wat], BLUE, 1.5, "5 4")
for t, p in wat:
    for q in (a.p(t, log10(p)), b.p(tc / t, log10(p / pc))):
        path(f"M{q[0] - 4:.1f} {q[1] - 4:.1f}l8 8m0 -8l-8 8", BLUE, 2)
text(a.x(480), a.y(2.6), "water", "start", BLUE)
text(b.x(1.52), b.y(-2.5), "water", "end", BLUE)
text(b.x(1.62), b.y(-1.1), "all five simple", "start")
text(b.x(1.62), b.y(-1.1) + 16, "fluids: one line", "start")
for i, (n, (_, _, _, color, kind)) in enumerate(FLUIDS.items()):
    mark(kind, a.x(545), a.y(2.1) + 16 * i, color)
    text(a.x(545) + 11, a.y(2.1) + 16 * i + 4, n, "start", color)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
