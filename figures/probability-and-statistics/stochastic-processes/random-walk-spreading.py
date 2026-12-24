"""Spreading of the one-dimensional random walk with steps of length l.

Left: seven simulated walks and the root-mean-square displacement sqrt(N).
Right: exact (binomial) distribution after 16 and 64 steps against the limiting Gaussian.
Used by content/probability-and-statistics/stochastic-processes/stochastic-processes.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/probability-and-statistics/stochastic-processes/random-walk-spreading.py
"""
import random
from math import comb, exp, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def path(d, color=INK, width=1.0, dash=""):
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{dash}/>')


def line(pts, color=INK, width=1.8, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), color, width, dash)


def dot(kind, x, y, color, r=3.5):
    if kind == "circle":
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')
    elif kind == "square":
        out.append(f'<rect x="{x - r:.1f}" y="{y - r:.1f}" width="{2 * r}" height="{2 * r}" fill="{color}"/>')
    else:
        out.append(f'<path d="M{x:.1f} {y - r - 1:.1f}l{r + 1} {2 * r}h-{2 * r + 2}z" fill="{color}"/>')


def scale(a, b, pa, pb):
    """Linear map sending the data interval [a, b] to the pixels [pa, pb]."""
    return lambda v: pa + (v - a) / (b - a) * (pb - pa)


def num(v):
    return f"{v:g}".replace("-", "−")


def axes(X, Y, xr, yr, xt, yt):
    """Frame at the left and bottom of a plot, with numbered ticks."""
    path(f"M{X(xr[0]):.1f} {Y(yr[1]):.1f}V{Y(yr[0]):.1f}H{X(xr[1]):.1f}"
         + "".join(f"M{X(v):.1f} {Y(yr[0]):.1f}v4" for v in xt)
         + "".join(f"M{X(xr[0]):.1f} {Y(v):.1f}h-4" for v in yt))
    for v in xt:
        text(X(v), Y(yr[0]) + 17, num(v), "middle")
    for v in yt:
        text(X(xr[0]) - 7, Y(v) + 4, num(v), "end")


def save(w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([svg, *out, "</svg>"]) + "\n", encoding="utf-8")


random.seed(4)
# --- Left: seven walks of 100 unit steps, with the rms displacement sqrt(N) ---
X, Y = scale(0, 100, 50, 340), scale(-30, 30, 250, 34)
axes(X, Y, (0, 100), (-30, 30), range(0, 101, 25), range(-30, 31, 10))
for i in range(7):
    x, pts = 0, [(X(0), Y(0))]
    for n in range(1, 101):
        x += random.choice((-1, 1))
        if n % 2 == 0:
            pts.append((X(n), Y(x)))
    line(pts, (BLUE, GREEN, OCHRE)[i % 3], 0.9)
for s in (1, -1):
    line([(X(n * n / 4), Y(s * n / 2)) for n in range(21)], RED, 2.2, "7 4")
text(X(3), 24, f"dashed: ±√{it('N')}, the rms displacement", color=RED)
text(X(50), 288, f"number of steps {it('N')}", "middle")
vtext(14, 142, f"position {it('x')} / {it('ℓ')}")

# --- Right: exact distribution after 16 and 64 steps, with the Gaussian of the same variance ---
X, Y = scale(-25, 25, 420, 645), scale(0, 0.22, 250, 34)
axes(X, Y, (-25, 25), (0, 0.22), range(-20, 21, 10), (0, 0.05, 0.1, 0.15, 0.2))
for n, color, kind, dash in ((16, BLUE, "circle", ""), (64, RED, "square", "5 3")):
    line([(X(x / 2), Y(2 * exp(-(x / 2) ** 2 / (2 * n)) / sqrt(2 * pi * n))) for x in range(-50, 51)],
         color, 1.4, dash)
    for x in range(-min(n, 24), min(n, 24) + 1, 2):
        dot(kind, X(x), Y(comb(n, (n + x) // 2) / 2 ** n), color, 2.6)
text(X(5), Y(0.165), f"{it('N')} = 16", color=BLUE)
text(X(9.5), Y(0.075), f"{it('N')} = 64", color=RED)
text(X(0), 288, f"position {it('x')} / {it('ℓ')}", "middle")
vtext(376, 142, "probability")
save(660, 300)
