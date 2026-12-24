"""Free motion of a damped oscillator released from rest, with natural frequency 20 rad/s.

Left: light damping, beta = 1 per second (Q = 10), inside its envelope. Right: the three regimes,
beta = 4 (under), 20 (critical) and 50 per second (over).
Used by content/mechanics/oscillations/damped-oscillator.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/oscillations/damping-regimes.py
"""
from math import atan2, cos, cosh, exp, pi, sin, sinh, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 310


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def curve(f, a, b, n, X, Y, color=INK, width=2, dash=""):
    """Polyline of y = f(t) for t from a to b, through the pixel maps X and Y."""
    ts = [a + (b - a) * i / n for i in range(n + 1)]
    path("M" + "L".join(f"{X(t):.1f} {Y(f(t)):.1f}" for t in ts), color, width, dash)


def dot(x, y, color, r=4):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

W_0 = 20.0
Y0, Y1 = 250, 34


def x(t, beta):
    """x(t) / x(0) for release from rest."""
    if beta < W_0:
        wd = sqrt(W_0 ** 2 - beta ** 2)
        return exp(-beta * t) * (cos(wd * t) + beta / wd * sin(wd * t))
    if beta == W_0:
        return exp(-beta * t) * (1 + beta * t)
    r = sqrt(beta ** 2 - W_0 ** 2)
    return exp(-beta * t) * (cosh(r * t) + beta / r * sinh(r * t))


def Y(v):
    return (Y0 + Y1) / 2 - v / 1.1 * (Y0 - Y1) / 2


def X(t):
    return 56 + t / 2 * 265


def X2(t):
    return 392 + t / 0.8 * 250


for f, end, ticks in ((X, 2, (0, 0.5, 1, 1.5, 2)), (X2, 0.8, (0, 0.2, 0.4, 0.6, 0.8))):
    path(f"M{f(0):.1f} {Y1}V{Y0}H{f(end):.1f}M{f(0):.1f} {Y(0):.1f}H{f(end):.1f}"
         + "".join(f"M{f(t):.1f} {Y0}v4" for t in ticks)
         + "".join(f"M{f(0):.1f} {Y(v / 2):.1f}h-4" for v in range(-2, 3)))
    for t in ticks:
        text(f(t), Y0 + 17, f"{t:g}", "middle")
    for v in range(-2, 3):
        text(f(0) - 7, Y(v / 2) + 4, f"{v / 2:g}".replace("-", "−"), "end")
    text(f(end / 2), Y0 + 40, f'time {it("t")} (s)', "middle")
    text(f(0) - 34, 18, f'{it("x")}({it("t")}) / {it("x")}(0)')

B = 1.0
wd = sqrt(W_0 ** 2 - B ** 2)
amp = W_0 / wd
for s in (1, -1):
    curve(lambda t: s * amp * exp(-B * t), 0, 2, 20, X, Y, RED, 1.5, "6 4")
curve(lambda t: x(t, B), 0, 2, 190, X, Y, BLUE, 1.8)
dot(X(1 / B), Y(amp * exp(-1)), RED)
path(f"M{X(1):.1f} {Y(amp * exp(-1)) - 6:.1f}V{Y(0.72):.1f}", RED)
text(X(1), Y(0.72) - 21, f'after 1/{it("β")} = 1 s', "middle", RED)
text(X(1), Y(0.72) - 6, f'envelope is 1/{it("e")} = 0.37', "middle", RED)

for b, color, dash in ((4.0, BLUE, ""), (20.0, RED, "7 4"), (50.0, GREEN, "2 3")):
    curve(lambda t: x(t, b), 0, 0.8, 90, X2, Y, color, 2, dash)
for i, (color, dash, s) in enumerate(((GREEN, "2 3", f'over: {it("β")} = 50 s⁻¹'), (BLUE, "", f'under: {it("β")} = 4 s⁻¹'),
                                      (RED, "7 4", f'critical: {it("β")} = 20 s⁻¹'))):
    path(f"M478 {44 + 18 * i}h28", color, 2, dash)
    text(513, 48 + 18 * i, s, "start", color)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
