"""Stability as curvature: splitting a uniform system into two unlike halves.

Left: a concave entropy S(U). Two halves with energies U0 - d and U0 + d have the mean entropy at
the middle of the chord, below the curve. Right: the free energy of a van der Waals fluid at
0.85 of the critical temperature, plus p_v V (a tilt that does not alter curvature). Where the
curve bends downwards the chord lies below it, and splitting is favoured.
Used by content/thermodynamics/thermodynamic-potentials/stability-conditions.md.
Run: python figures/thermodynamics/thermodynamic-potentials/stability-chords.py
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


a = Axes((40, 300, 34, 262), (0, 4), (-0.6, 1.6))
s = lambda u: log(u)
line([(40, 34), (40, 262), (300, 262)])
a.plot([(u, s(u)) for u in grid(0.56, 4, 40)], BLUE, 2.4)
U0, D = 2, 1.2
a.plot([(U0 - D, s(U0 - D)), (U0 + D, s(U0 + D))], OCHRE, 1.8, "6 4")
mid = (s(U0 - D) + s(U0 + D)) / 2
for u in (U0 - D, U0 + D):
    dot(*a.at(u, s(u)), OCHRE)
dot(*a.at(U0, s(U0)), BLUE)
dot(*a.at(U0, mid), OCHRE, hollow=True)
x, y = a.at(U0, s(U0))
text(x - 8, y - 9, "equal halves", "end", BLUE)
x, y = a.at(U0, mid)
text(x + 8, y + 18, "unequal halves:", color=OCHRE)
text(x + 8, y + 33, "less entropy", color=OCHRE)
for u, name in ((U0 - D, "U₀ \u2212 δ"), (U0, "U₀"), (U0 + D, "U₀ + δ")):
    x = a.at(u, 0)[0]
    line([(x, 262), (x, 266)])
    text(x, 279, name, "middle")
text(170, 299, "energy of one half", "middle")
text(26, 148, "entropy of one half", "middle", extra=' transform="rotate(-90 26 148)"')
text(40, 18, "Concave entropy: stable")

T = 0.85
P = lambda v: 8 * T / (3 * v - 1) - 3 / v ** 2


def root(f, lo, hi):
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (f(m) > 0) == (f(lo) > 0) else (lo, m)
    return lo


F = lambda v: -8 * T / 3 * log(3 * v - 1) - 3 / v
slope = lambda v: -24 * T / (3 * v - 1) ** 2 + 6 / v ** 3
s1, s2 = root(slope, 0.5, 1), root(slope, 1, 3)          # spinodal volumes
gap = lambda p: (F(root(lambda v: P(v) - p, 0.4, s1)) + p * root(lambda v: P(v) - p, 0.4, s1)
                 - F(root(lambda v: P(v) - p, s2, 50)) - p * root(lambda v: P(v) - p, s2, 50))
pv = root(gap, max(P(s1), 0.05) + 1e-6, P(s2) - 1e-6)     # vapour pressure
vl, vg = root(lambda v: P(v) - pv, 0.4, s1), root(lambda v: P(v) - pv, s2, 50)
g = lambda v: F(v) + pv * v - F(vl) - pv * vl
print(f"spinodal {s1:.3f} {s2:.3f}; p_v {pv:.4f}; coexistence {vl:.3f} {vg:.3f}")
b = Axes((388, 648, 34, 262), (0.4, 4), (-0.04, 0.2))
line([(388, 34), (388, 262), (648, 262)])
b.plot([(v, g(v)) for v in grid(0.484, s1, 18)], BLUE, 2.4)
b.plot([(v, g(v)) for v in grid(s1, s2, 24)], RED, 2.4, "3 3")
b.plot([(v, g(v)) for v in grid(s2, 4, 24)], BLUE, 2.4)
b.plot([(vl, 0), (vg, 0)], GREEN, 1.8, "9 4")
V0, D = 1.15, 0.35
b.plot([(V0 - D, g(V0 - D)), (V0 + D, g(V0 + D))], OCHRE, 1.8, "6 4")
for v in (V0 - D, V0 + D):
    dot(*b.at(v, g(v)), OCHRE)
dot(*b.at(V0, (g(V0 - D) + g(V0 + D)) / 2), OCHRE, hollow=True)
dot(*b.at(V0, g(V0)), RED)
for v, name in ((vl, "liquid"), (vg, "vapour")):
    dot(*b.at(v, 0), GREEN)
    text(b.at(v, 0)[0] - 6, b.at(v, 0)[1] + 20, name, color=GREEN)
x, y = b.at(1.75, g(V0))
text(x, y - 34, "dotted: unstable,", color=RED)
text(x, y - 19, "chord below curve", color=RED)
text(518, 283, "volume of one half", "middle")
text(374, 148, "free energy + p<tspan font-size=\"9\" dy=\"3\">v</tspan><tspan dy=\"-3\">V</tspan>",
     "middle", extra=' transform="rotate(-90 374 148)"')
text(388, 18, "Van der Waals fluid below T<tspan font-size=\"9\" dy=\"3\">c</tspan>")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
