"""Response of a driven oscillator: approach to the steady state, and the phase lag.

Top: natural frequency 20 rad/s, damping rate 2 per second, driven at 15 rad/s by F0 cos(wt).
Two different starts end in the same steady motion; lengths in units of F0/k.
Bottom: phase lag delta of the displacement behind the force against the driving frequency.
Used by content/mechanics/oscillations/driven-oscillator.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/oscillations/driven-transient-and-phase.py
"""
from math import atan2, cos, degrees, exp, hypot, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 500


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

W_0, BETA, W_D = 20.0, 2.0, 15.0
re, im = W_0 ** 2 - W_D ** 2, 2 * BETA * W_D
AMP, LAG = W_0 ** 2 / hypot(re, im), atan2(im, re)
WF = sqrt(W_0 ** 2 - BETA ** 2)     # frequency of the free damped motion


def steady(t):
    return AMP * cos(W_D * t - LAG)


def x(t, x0):
    """Released from rest at x0: steady state plus transient."""
    c = x0 - steady(0)
    s = (BETA * c - AMP * W_D * sin(LAG)) / WF
    return steady(t) + exp(-BETA * t) * (c * cos(WF * t) + s * sin(WF * t))


def X(t):
    return 60 + t / 2.5 * 580


def Y(v):
    return 122 - v / 4 * 80


path(f"M{X(0):.1f} 38V206H{X(2.5):.1f}M{X(0):.1f} {Y(0):.1f}H{X(2.5):.1f}"
     + "".join(f"M{X(i / 2):.1f} 206v4" for i in range(6)) + "".join(f"M{X(0):.1f} {Y(v):.1f}h-4" for v in (-4, -2, 0, 2, 4)))
curve(lambda t: x(t, 4), 0, 2.5, 170, X, Y, RED, 2, "7 3")
curve(lambda t: x(t, 0), 0, 2.5, 170, X, Y, BLUE, 1.8)
path("M250 22h28", BLUE, 2)
text(284, 26, f'start at {it("x")} = 0', "start", BLUE)
path("M420 22h28", RED, 2, "7 3")
text(454, 26, f'start at {it("x")} = 4 {it("F")}₀/{it("k")}', "start", RED)
for i in range(6):
    text(X(i / 2), 223, f"{i / 2:g}", "middle")
for v in (-4, -2, 0, 2, 4):
    text(X(0) - 7, Y(v) + 4, str(v).replace("-", "−"), "end")
text(X(1.25), 243, f'time {it("t")} (s)', "middle")
text(20, 26, f'displacement / ({it("F")}₀/{it("k")})')


def XP(r):
    return 60 + r / 2 * 580


def YP(d):
    return 450 - d / 180 * 160


path(f"M60 282V450H{XP(2):.1f}" + "".join(f"M{XP(i / 2):.1f} 450v4" for i in range(5))
     + "".join(f"M60 {YP(d):.1f}h-4" for d in (0, 45, 90, 135, 180)))
path(f"M60 {YP(90):.1f}H{XP(1):.1f}V450", INK, 1, "2 3")
for q, color, dash in ((2, GREEN, "2 3"), (5, BLUE, ""), (50, RED, "8 3")):
    curve(lambda r: degrees(atan2(r / q, 1 - r * r)), 0, 2, 120, XP, YP, color, 2, dash)
dot(XP(1), YP(90), INK, 4.5)
for i, (q, color, dash) in enumerate(((2, GREEN, "2 3"), (5, BLUE, ""), (50, RED, "8 3"))):
    path(f"M500 {376 + 20 * i}h28", color, 2, dash)
    text(536, 380 + 20 * i, f'{it("Q")} = {q}', "start", color)
text(XP(0.35), YP(90) - 8, "quarter cycle behind the force", "middle")
text(XP(0.03), YP(26), "in step with the force")
text(XP(1.75), YP(180) - 9, "opposite to the force", "middle")
for i in range(5):
    text(XP(i / 2), 467, f"{i / 2:g}", "middle")
for d in (0, 45, 90, 135, 180):
    text(53, YP(d) + 4, f"{d}°", "end")
text(XP(1), 489, f'driving frequency {it("ω")} / {it("ω")}₀', "middle")
text(20, 272, f'phase lag {it("δ")}')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
