"""Boundary layer of eps y'' + (1 + x) y' + y = 0 with y(0) = y(1) = 1.

Left: eps = 0.05, exact solution with the outer, inner and composite approximations.
Right: exact solution for eps = 0.2, 0.05 and 0.01, narrowing onto the outer solution.
Used by content/analysis/variational-and-asymptotic-methods/mathematical-boundary-layers.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/variational-and-asymptotic-methods/boundary-layer-matching.py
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

TOP, BOT, N = 40, 246, 4000


def solve(eps):
    """Exact y on a grid: eps y' + (1 + x) y = c is first order, c is fixed by y(1) = 1."""
    def g(x):
        return (x + x * x / 2) / eps
    j, h = [0.0], 1 / N
    for i in range(N):  # j(x) = integral of exp(g(s) - g(x)) over 0 < s < x, Simpson steps
        a, b = i * h, (i + 1) * h
        ea, em = exp(g(a) - g(b)), exp(g((a + b) / 2) - g(b))
        j.append(j[-1] * ea + h / 6 * (ea + 4 * em + 1))
    c = (1 - exp(-g(1))) * eps / j[-1]
    return [exp(-g(i * h)) + c / eps * j[i] for i in range(N + 1)]


def outer(x):
    return 2 / (1 + x)


grid = [i / 200 for i in range(40)] + [0.2 + i / 25 for i in range(21)]  # finer in the layer
EPS = 0.05
X, Y = scale(0, 1, 52, 322), scale(0.8, 2.1, BOT, TOP)
out.append(f'<rect x="52" y="{TOP}" width="{X(3 * EPS) - 52:.1f}" height="{BOT - TOP}" fill="#ece4d6"/>')
out += frame(X, Y, (0, 0.2, 0.4, 0.6, 0.8, 1), (1, 1.5, 2), 52, BOT)
y = solve(EPS)
out.append(path([(X(x), Y(outer(x))) for x in grid], BLUE, 2, "8 4"))
out.append(path([(X(x), Y(2 - exp(-x / EPS))) for x in grid if x <= 0.5], RED, 2, "2 3"))
out.append(path([(X(x), Y(y[round(x * N)])) for x in grid], INK, 2))
out += [f'<circle cx="{X(x):.1f}" cy="{Y(outer(x) - exp(-x / EPS)):.1f}" r="3" fill="white" stroke="{GREEN}" '
        f'stroke-width="1.4"/>' for x in (0, 0.02, 0.05, 0.1, 0.16, 0.25, 0.4, 0.55, 0.7, 0.85, 1)]
out += [text(X(0.52), Y(2) + 4, "inner", "start", RED), text(X(0.045), Y(2) - 6, "outer", "start", BLUE),
        text(X(0.56), Y(1.42), "exact", "start"),
        f'<circle cx="{X(0.42):.1f}" cy="{Y(0.93) - 4:.1f}" r="3" fill="white" stroke="{GREEN}" stroke-width="1.4"/>',
        text(X(0.42) + 9, Y(0.93), "composite", "start", GREEN),
        text(X(0.075), Y(0.87), "layer"),
        text(187, BOT + 38, f"position {it('x')}"), side(14, 143, f"solution {it('y')}"),
        text(187, 18, f"Pieces of the solution, {it('ε')} = 0.05")]

X = scale(0, 1, 376, 646)
out += frame(X, Y, (0, 0.2, 0.4, 0.6, 0.8, 1), (1, 1.5, 2), 376, BOT)
out.append(path([(X(x), Y(outer(x))) for x in grid], BLUE, 1.4, "8 4"))
for k, (eps, color, dash) in enumerate(((0.2, OCHRE, "2 3"), (0.05, INK, ""), (0.01, RED, "10 3 2 3"))):
    y = solve(eps)
    out.append(path([(X(x), Y(y[round(x * N)])) for x in grid], color, 2, dash))
    out += [seg(f"M530 {56 + 18 * k}h28", color, 2, dash), text(565, 60 + 18 * k, f"{it('ε')} = {eps}", "start")]
out += [seg("M530 110h28", BLUE, 1.4, "8 4"), text(565, 114, "outer", "start"),
        text(511, BOT + 38, f"position {it('x')}"), text(511, 18, f"Exact solution for smaller {it('ε')}")]
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
