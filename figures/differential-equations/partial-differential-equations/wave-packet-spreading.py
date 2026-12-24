"""Spreading of a free Gaussian wave packet at rest, compared with real diffusion.

Time is in units of 2 m s0^2 / hbar, lengths in units of the initial width s0. Left: Re psi (solid)
between the envelopes +-|psi| (dashed) at tau = 0 and tau = 3. Right: width against time, and the
width that a diffusing Gaussian would have with diffusivity D = hbar / 2m.
Used by content/differential-equations/partial-differential-equations/schrodinger-equation-as-a-pde.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/partial-differential-equations/wave-packet-spreading.py
"""
from math import atan2, cos, exp, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py
W, H = 660, 300
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def path(d, color=INK, width=1, dash="", extra=""):
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{dash}{extra}/>')


def curve(points, *style, **kw):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), *style, **kw)


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def arrow(x0, y0, x1, y1, color=INK, width=1.5):
    a = atan2(y1 - y0, x1 - x0)
    head = "".join(f"M{x1:.1f} {y1:.1f}L{x1 - 7 * cos(a + s):.1f} {y1 - 7 * sin(a + s):.1f}" for s in (-0.45, 0.45))
    path(f"M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}{head}", color, width)


L, R = 40, 330


def psi(x, tau):
    """|psi| and phase of the packet, normalised to |psi(0,0)| = 1."""
    s2 = 1 + tau * tau
    return s2**-0.25 * exp(-x * x / 4 / s2), tau * x * x / 4 / s2 - 0.5 * atan2(tau, 1)


def px(x):
    return L + (x + 10) / 20 * (R - L)


for tau, y0, name in ((0, 105, "0"), (3, 215, "3")):
    path(f"M{L} {y0}H{R}", INK, 0.8)
    xs = [-10 + 0.25 * i for i in range(81)]
    for sign in (1, -1):
        curve([(px(x), y0 - sign * 62 * psi(x, tau)[0]) for x in xs[::2]], OCHRE, 1.3, "5 3")
    curve([(px(x), y0 - 62 * psi(x, tau)[0] * cos(psi(x, tau)[1])) for x in xs], BLUE, 2)
    text(L, y0 - 24, f"{it('τ')} = {name}")
path(f"M{L} 262H{R}" + "".join(f"M{px(x):.1f} 262v4" for x in (-10, -5, 0, 5, 10)))
for x in (-10, -5, 0, 5, 10):
    text(px(x), 279, str(x).replace("-", "−"), "middle")
text((L + R) / 2, 295, f"position {it('x')} / {it('σ')}₀", "middle")
path(f"M{L} 20h24", BLUE, 2)
text(L + 30, 24, f"Re {it('ψ')}")
path(f"M{L + 100} 20h24", OCHRE, 1.3, "5 3")
text(L + 130, 24, f"envelope ±|{it('ψ')}|")

A, Z, T, B = 410, 636, 30, 256


def qx(t):
    return A + t / 6 * (Z - A)


def qy(s):
    return B - s / 6.5 * (B - T)


path(f"M{A} {T}V{B}H{Z}" + "".join(f"M{qx(t):.1f} {B}v4" for t in range(7))
     + "".join(f"M{A} {qy(s):.1f}h-4" for s in range(7)))
curve([(qx(i / 6), qy(sqrt(1 + (i / 6) ** 2))) for i in range(37)], BLUE, 2.2)
curve([(qx(i / 6), qy(sqrt(1 + i / 3))) for i in range(37)], RED, 2, "7 4")
path(f"M{qx(0)} {qy(0)}L{qx(6):.1f} {qy(6):.1f}", INK, 1, "2 3")
for t in range(7):
    text(qx(t), B + 17, t, "middle")
    text(A - 7, qy(t) + 4, t, "end")
text((A + Z) / 2, B + 36, f"time {it('τ')} = {it('ħt')} / 2{it('mσ')}₀²", "middle")
vtext(382, 143, f"width {it('σ')} / {it('σ')}₀")
text(qx(3.9), qy(4.9), "Schrödinger", "end", BLUE)
text(qx(4), qy(2.35), "diffusion", color=RED)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
