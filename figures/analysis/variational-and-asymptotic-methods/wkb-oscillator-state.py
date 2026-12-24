"""Harmonic oscillator state n = 4: exact wave function against the WKB approximation.

Dimensionless position xi = x sqrt(m omega / hbar); local momentum p = sqrt(2n + 1 - xi^2) in
units of sqrt(m hbar omega). The WKB amplitude is fixed by the classical distribution,
psi = sqrt(2 / (pi |p|)) sin(theta + pi/4), and diverges at the turning points xi = +-3.
Used by content/analysis/variational-and-asymptotic-methods/wkb-approximation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/variational-and-asymptotic-methods/wkb-oscillator-state.py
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

N, B = 4, 3.0  # quantum number and turning point sqrt(2n + 1)
TOP, BOT = 40, 264
X, Y = scale(-4.8, 4.8, 52, 646), scale(-0.85, 1.05, BOT, TOP)


def exact(x):
    h = 16 * x**4 - 48 * x**2 + 12  # Hermite polynomial H_4
    return h * exp(-x * x / 2) / sqrt(2**N * factorial(N) * sqrt(pi))


def wkb(x):
    """Even in x, so work with r = |x|; the phase is counted from the right turning point."""
    r = abs(x)
    if r < B:
        phase = 0.5 * (B * B * acos(r / B) - r * sqrt(B * B - r * r))
        return sqrt(2 / pi) / (B * B - r * r) ** 0.25 * sin(phase + pi / 4)
    decay = 0.5 * (r * sqrt(r * r - B * B) - B * B * acosh(r / B))
    return 0.5 * sqrt(2 / pi) / (r * r - B * B) ** 0.25 * exp(-decay)


for a, b in ((-4.8, -B), (B, 4.8)):
    out.append(f'<rect x="{X(a):.1f}" y="{TOP}" width="{X(b) - X(a):.1f}" height="{BOT - TOP}" fill="#ece4d6"/>')
out += frame(X, Y, range(-4, 5), (-0.5, 0, 0.5, 1), 52, BOT)
out.append(seg(f"M52 {Y(0):.1f}H646", INK, 0.6))
out.append(seg(f"M{X(-B):.1f} {TOP}V{BOT}M{X(B):.1f} {TOP}V{BOT}", INK, 1, "2 3"))
out.append(path([(X(i / 20), Y(exact(i / 20))) for i in range(-96, 97)], INK, 2))


def branch(a, b, n):
    pts = [a + (b - a) * i / n for i in range(n + 1)]
    return path([(X(x), Y(wkb(x))) for x in pts if wkb(x) < 1.05], RED, 2, "7 4")


out += [branch(-4.8, -3.004, 45), branch(-2.996, 2.996, 150), branch(3.004, 4.8, 45)]
out += [text(X(-3.9), 56, "forbidden"), text(X(0), 56, "allowed"), text(X(3.9), 56, "forbidden"),
        text(X(3.25), 80, "turning", "start"), text(X(3.25), 94, "point", "start"),
        seg("M258 244h28", INK, 2), text(292, 248, "exact", "start"),
        seg("M352 244h28", RED, 2, "7 4"), text(386, 248, "WKB", "start"),
        text(349, BOT + 38, f"position {it('ξ')} = {it('x')}/√({it('ħ/mω')})"),
        side(14, 152, f"wave function {it('ψ')}"),
        text(349, 20, f"Harmonic oscillator, state {it('n')} = 4")]
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
