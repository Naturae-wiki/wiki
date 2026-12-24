"""Measuring g with a simple pendulum.

(a) T^2 against length L for an illustrative data set: five lengths, each timed over
    20 swings. The times were made from g = 9.81 m/s^2 with fixed small offsets of a few
    hundredths of a second added, to stand in for timing scatter; they are not real
    measurements. A straight line T^2 = (4 pi^2 / g) L + b is fitted by least squares,
    with an intercept b to absorb an unknown offset in where L is measured from.
(b) Fractional increase of the period with amplitude theta0: the exact result
    T / T0 = 1 / AGM(1, cos(theta0 / 2)) and the first correction theta0^2 / 16.
Used by content/experimental-methods/classical-laboratory/mechanics-experiments.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/experimental-methods/classical-laboratory/pendulum-g-measurement.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
G_TRUE = 9.81
LENGTHS = [0.300, 0.500, 0.700, 0.900, 1.100]          # m
OFFSETS = [0.08, -0.10, 0.05, -0.06, 0.09]             # s, added to the time of 20 swings
T20 = [round(20 * 2 * math.pi * math.sqrt(L / G_TRUE) + d, 2) for L, d in zip(LENGTHS, OFFSETS)]
T2 = [(t / 20) ** 2 for t in T20]


def fit(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    icpt = my - slope * mx
    res = [y - (slope * x + icpt) for x, y in zip(xs, ys)]
    s2 = sum(r * r for r in res) / (n - 2)
    return slope, icpt, math.sqrt(s2 / sxx)


SLOPE, ICPT, SSLOPE = fit(LENGTHS, T2)
G_FIT = 4 * math.pi ** 2 / SLOPE
G_ERR = G_FIT * SSLOPE / SLOPE

W, H = 720, 340
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="sans-serif">']


def text(x, y, s, colour=INK, size=12, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
               f'text-anchor="{anchor}"{extra}>{s}</text>')


def axes(x0, x1, y0, y1, xlabel, ylabel, title, xt, yt, sx, sy):
    out.append(f'<path d="M {x0} {y0} L {x0} {y1} L {x1} {y1}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    for v, lab in xt:
        out.append(f'<line x1="{sx(v):.1f}" y1="{y1}" x2="{sx(v):.1f}" y2="{y1 + 5}" stroke="{INK}"/>')
        text(sx(v), y1 + 19, lab)
    for v, lab in yt:
        out.append(f'<line x1="{x0 - 5}" y1="{sy(v):.1f}" x2="{x0}" y2="{sy(v):.1f}" stroke="{INK}"/>')
        text(x0 - 9, sy(v) + 4, lab, anchor="end")
    text((x0 + x1) / 2, y1 + 40, xlabel, size=13)
    xm = x0 - 46
    text(xm, (y0 + y1) / 2, ylabel, size=13, extra=f' transform="rotate(-90 {xm} {(y0 + y1) / 2})"')
    text((x0 + x1) / 2, y0 - 10, title, size=13)


# (a) T^2 against L
x0, x1, y0, y1 = 80, 330, 40, 260
sx = lambda v: x0 + (x1 - x0) * v / 1.2
sy = lambda v: y1 - (y1 - y0) * v / 5.0
axes(x0, x1, y0, y1, "length L (m)", "T\u00b2 (s\u00b2)", "(a) linearized data and fit",
     [(v, f"{v:g}") for v in (0, 0.4, 0.8, 1.2)], [(v, f"{v:g}") for v in (0, 1, 2, 3, 4, 5)], sx, sy)
out.append(f'<line x1="{sx(0):.1f}" y1="{sy(ICPT):.1f}" x2="{sx(1.2):.1f}" y2="{sy(SLOPE * 1.2 + ICPT):.1f}" '
           f'stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 4"/>')
for L, y in zip(LENGTHS, T2):
    out.append(f'<circle cx="{sx(L):.1f}" cy="{sy(y):.1f}" r="4.5" fill="{RED}"/>')
text(sx(0.05), sy(4.5), f"slope {SLOPE:.3f} s\u00b2/m", BLUE, 12, "start")
text(sx(0.05), sy(4.5) + 16, f"g = {G_FIT:.2f} \u00b1 {G_ERR:.2f} m/s\u00b2", BLUE, 12, "start")

# (b) amplitude correction
x0, x1, y0, y1 = 460, 690, 40, 260
sx = lambda v: x0 + (x1 - x0) * v / 40
sy = lambda v: y1 - (y1 - y0) * v / 3.5
axes(x0, x1, y0, y1, "amplitude \u03b8\u2080 (degrees)", "period increase (%)", "(b) the small-angle error",
     [(v, f"{v}") for v in (0, 10, 20, 30, 40)], [(v, f"{v:g}") for v in (0, 1, 2, 3)], sx, sy)


def agm(a, b):
    for _ in range(30):
        a, b = (a + b) / 2, math.sqrt(a * b)
    return a


exact = lambda d: 100 * (1 / agm(1, math.cos(math.radians(d) / 2)) - 1)
approx = lambda d: 100 * math.radians(d) ** 2 / 16
for f, colour, dash in ((exact, GREEN, None), (approx, OCHRE, "5 4")):
    pts = " ".join(f"{'M' if i == 0 else 'L'} {sx(i):.1f} {sy(f(i)):.1f}" for i in range(0, 41, 2))
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{pts}" fill="none" stroke="{colour}" stroke-width="2"{da}/>')
text(sx(4), sy(2.6), "exact", GREEN, 12, "start")
text(sx(4), sy(2.6) + 16, "\u03b8\u2080\u00b2/16 (dashed)", OCHRE, 12, "start")
out.append(f'<circle cx="{sx(10):.1f}" cy="{sy(exact(10)):.1f}" r="4" fill="{RED}"/>')
text(sx(10) - 6, sy(exact(10)) - 10, f"10\u00b0: {exact(10):.2f}%", RED, 12, "end")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")

if __name__ == "__main__":
    print("T20", T20, "T2", [round(v, 4) for v in T2])
    print("slope", SLOPE, "icpt", ICPT, "sslope", SSLOPE, "g", G_FIT, "+-", G_ERR)
    print("exact 10, 20 deg %", exact(10), exact(20), approx(10), approx(20))
