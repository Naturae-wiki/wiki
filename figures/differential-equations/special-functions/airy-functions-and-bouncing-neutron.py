"""Airy functions and the quantum states of a particle bouncing on a mirror under gravity.

Left: Ai and Bi, with the large-|x| forms of Ai (circles). Right: the first three states of a
neutron above a mirror, Ai((z - h_n)/l), drawn at their energies on the potential m g z.
Both functions come from the power series of y'' = x y about x = 0.
Used by content/differential-equations/special-functions/airy-functions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/special-functions/airy-functions-and-bouncing-neutron.py
"""
from math import *
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320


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

TOP, BOT = 40, 264
C1 = 1 / (3 ** (2 / 3) * gamma(2 / 3))
C2 = 1 / (3 ** (1 / 3) * gamma(1 / 3))


def airy(x):
    """Ai and Bi from the two power series."""
    f = t = 1.0
    g = u = x
    for n in range(1, 60):
        t *= x**3 / ((3 * n - 1) * 3 * n)
        u *= x**3 / ((3 * n + 1) * 3 * n)
        f, g = f + t, g + u
    return C1 * f - C2 * g, sqrt(3) * (C1 * f + C2 * g)


def zero(n):
    """n-th zero of Ai, by Newton iteration from the asymptotic estimate."""
    x = -((3 * pi * (4 * n - 1) / 8) ** (2 / 3))
    for _ in range(20):
        slope = (airy(x + 1e-5)[0] - airy(x - 1e-5)[0]) / 2e-5
        x -= airy(x)[0] / slope
    return x


def far(x):
    """Leading asymptotic form of Ai."""
    z = 2 / 3 * abs(x) ** 1.5
    if x > 0:
        return exp(-z) / (2 * sqrt(pi) * x**0.25)
    return sin(z + pi / 4) / (sqrt(pi) * (-x) ** 0.25)


# --- Left: the functions ---
X, Y = scale(-8, 3, 46, 366), scale(-0.6, 1.2, BOT, TOP)
out += frame(X, Y, range(-8, 4, 2), (-0.5, 0, 0.5, 1), 46, BOT)
out.append(seg(f"M46 {Y(0):.1f}H{X(3):.1f}", INK, 0.6))
out.append(seg(f"M{X(0):.1f} {TOP}V{BOT}", INK, 1, "2 3"))
xs = [-8 + i / 12 for i in range(133)]
out.append(path([(X(x), Y(airy(x)[1])) for x in xs if airy(x)[1] < 1.2], RED, 2, "8 4"))
out.append(path([(X(x), Y(airy(x)[0])) for x in xs], BLUE, 2.2))
out += [f'<circle cx="{X(x):.1f}" cy="{Y(far(x)):.1f}" r="3" fill="white" stroke="{INK}"/>'
        for x in [-7.75 + 0.5 * i for i in range(15)] + [0.75, 1.25, 1.75, 2.25, 2.75]]
out += [text(X(1.05) + 6, Y(1.02), "Bi", "start", RED), text(X(0.75), Y(0.32), "Ai", "start", BLUE),
        text(X(-4), 56, "oscillating"), text(X(1.7), Y(-0.3), "Ai decays,"), text(X(1.7), Y(-0.3) + 15, "Bi grows"),
        text(206, BOT + 38, f"{it('x')}"),
        text(206, 18, "Ai, Bi and the large-|x| form of Ai (○)")]

# --- Right: neutron above a mirror ---
L, MGL = 5.8686, 0.60165  # length scale in micrometres, energy scale m g l in peV
X, Y = scale(0, 50, 424, 646), scale(0, 4.4, BOT, TOP)
out += frame(X, Y, range(0, 51, 10), range(0, 5), 424, BOT)
out.append(path([(X(0), Y(0)), (X(4.4 * L / MGL), Y(4.4))], INK, 1.4))
for n, color, dash in ((1, BLUE, ""), (2, RED, "8 4"), (3, GREEN, "2 3")):
    a = zero(n)
    e = -a * MGL
    out.append(seg(f"M424 {Y(e):.1f}H646", color, 0.8))
    zs = [i * 0.8 for i in range(63)]
    out.append(path([(X(z), Y(e + 0.85 * airy(z / L + a)[0])) for z in zs], color, 2, dash))
    out.append(text(644, Y(e) - 5, f"{it('n')} = {n}", "end", color))
out += [text(X(37), Y(4.1), f"{it('mgz')}", "end"),
        text(535, BOT + 38, f"height {it('z')} / μm"), side(398, 152, "energy / peV"),
        text(535, 18, "Neutron above a mirror")]
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
