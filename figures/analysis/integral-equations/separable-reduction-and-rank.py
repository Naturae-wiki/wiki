"""How a separable kernel reduces an integral equation to a few numbers.

Left: phi = 1 + integral of (x + t) phi(t) over [0, 1]. The solution is the source plus
c1 a1(x) + c2 a2(x) with a1 = x, a2 = 1, c1 = -12, c2 = -7. Right: phi = 1 + (1/2) integral of
exp(x t) phi(t), with exp(x t) replaced by the first N terms of its series.
Used by content/analysis/integral-equations/separable-kernels.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/integral-equations/separable-reduction-and-rank.py
"""
from math import *
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300


def scale(lo, hi, p_lo, p_hi):
    """Linear map from the data interval [lo, hi] to the pixels [p_lo, p_hi]."""
    return lambda v: p_lo + (v - lo) / (hi - lo) * (p_hi - p_lo)


def path(points, color=INK, width=2, dash=""):
    """Polyline through pixel points."""
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


def seg(d, color=INK, width=1, dash=""):
    """Stroked SVG path."""
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


def text(x, y, s, anchor="middle", color=INK, size=12):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" font-size="{size}">{s}</text>'


def side(x, y, s):
    """Vertical axis label."""
    return f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>'


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def num(v):
    return f"{v:g}".replace("-", "−")


def frame(X, Y, xt, yt, x0, y0):
    """Left and bottom axes with ticks and numbers; x0 and y0 are the axis corner in pixels."""
    d = f"M{x0:.1f} {Y(yt[-1]):.1f}V{y0:.1f}H{X(xt[-1]):.1f}"
    d += "".join(f"M{X(v):.1f} {y0:.1f}v4" for v in xt)
    d += "".join(f"M{x0:.1f} {Y(v):.1f}h-4" for v in yt)
    return [seg(d)] + [text(X(v), y0 + 17, num(v)) for v in xt] + [
        text(x0 - 7, Y(v) + 4, num(v), "end") for v in yt]


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']

TOP, BOT = 40, 246


def solve(a, b):
    """Gaussian elimination with pivoting for a small linear system."""
    n, m = len(b), [row[:] + [v] for row, v in zip(a, b)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(m[r][i]))
        m[i], m[p] = m[p], m[i]
        for r in range(n):
            if r != i:
                f = m[r][i] / m[i][i]
                m[r] = [u - f * v for u, v in zip(m[r], m[i])]
    return [m[i][n] / m[i][i] for i in range(n)]


# --- Left: the pieces of the solution for K = x + t ---
c1, c2 = solve([[1 - 1 / 2, -1], [-1 / 3, 1 - 1 / 2]], [1, 1 / 2])
X, Y = scale(0, 1, 52, 250), scale(-20, 4, BOT, TOP)
out += frame(X, Y, (0, 0.5, 1), (-20, -15, -10, -5, 0), 52, BOT)
out.append(seg(f"M52 {Y(0):.1f}H250", INK, 0.6))
for f, color, dash in ((lambda x: 1, OCHRE, "10 3 2 3"), (lambda x: c1 * x, BLUE, "8 4"),
                       (lambda x: c2, GREEN, "2 3"), (lambda x: 1 + c1 * x + c2, INK, "")):
    out.append(path([(X(0), Y(f(0))), (X(1), Y(f(1)))], color, 2.2, dash))
out += [text(151, Y(1) - 8, f"source {it('f')} = 1", color=OCHRE),
        text(X(0.36), Y(-2.4), f"{num(round(c1))} · {it('x')}", "start", BLUE),
        text(X(0.98), Y(-7) - 7, f"{num(round(c2))} · 1", "end", GREEN),
        text(X(0.12), Y(-13), f"sum = {it('φ')}", "start"),
        text(151, BOT + 38, f"position {it('x')}"),
        text(151, 18, f"{it('K')} = {it('x')} + {it('t')}: two numbers suffice")]

# --- Right: truncations of the kernel exp(x t) ---
LAM = 0.5
X, Y = scale(0, 1, 330, 600), scale(1.5, 4, BOT, TOP)


def approx(n):
    """Coefficients of phi_N for a_i = x^i, b_i = t^i / i!."""
    a = [[(i == j) - LAM / (i + j + 1) / factorial(j) for i in range(n)] for j in range(n)]
    return solve(a, [1 / (j + 1) / factorial(j) for j in range(n)])


out += frame(X, Y, (0, 0.5, 1), (1.5, 2, 2.5, 3, 3.5, 4), 330, BOT)
xs = [i / 25 for i in range(26)]
for n, color, dash in ((1, OCHRE, "2 3"), (2, GREEN, "10 3 2 3"), (3, BLUE, "8 4"), (12, INK, "")):
    c = approx(n)
    ys = [1 + LAM * sum(v * x**i for i, v in enumerate(c)) for x in xs]
    out.append(path([(X(x), Y(y)) for x, y in zip(xs, ys)], color, 2, dash))
    out.append(text(606, Y(ys[-1]) + (1 if n == 12 else 6), "exact" if n == 12 else f"{it('N')} = {n}", "start", color))
out += [text(465, BOT + 38, f"position {it('x')}"), side(292, 143, f"solution {it('φ')}"),
        text(465, 18, f"{it('K')} = exp({it('xt')}) cut after {it('N')} terms")]
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
