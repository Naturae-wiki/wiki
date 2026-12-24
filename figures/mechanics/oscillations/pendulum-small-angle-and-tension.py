"""The small-angle approximation and the tension of the string of a simple pendulum.

Left: sin(theta) against its approximation theta (in radians). Right: tension over weight during
a swing of amplitude 60 degrees, T/mg = 3 cos(theta) - 2 cos(theta0), against cos(theta) alone,
the value for a bob held at rest at that angle.
Used by content/mechanics/oscillations/simple-pendulum.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/oscillations/pendulum-small-angle-and-tension.py
"""
from math import cos, pi, radians, sin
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

Y0, Y1 = 250, 34


def X(d):                            # left plot, degrees
    return 56 + d / 90 * 250


def Y(v):
    return Y0 - v / 1.6 * (Y0 - Y1)


path(f"M{X(0):.1f} {Y1}V{Y0}H{X(90):.1f}" + "".join(f"M{X(d):.1f} {Y0}v4" for d in range(0, 91, 15))
     + "".join(f"M{X(0):.1f} {Y(v / 2):.1f}h-4" for v in range(4)))
curve(lambda d: radians(d), 0, 90, 1, X, Y, RED, 2, "7 4")
curve(lambda d: sin(radians(d)), 0, 90, 40, X, Y, BLUE)
for d in (30, 60):
    path(f"M{X(d):.1f} {Y(sin(radians(d))):.1f}V{Y(radians(d)):.1f}", INK, 1.5)
    dot(X(d), Y(sin(radians(d))), BLUE, 3.5)
    dot(X(d), Y(radians(d)), RED, 3.5)
    err = 100 * (radians(d) / sin(radians(d)) - 1)
    text(X(d) + 8, Y(sin(radians(d))) + 18, f"{err:.1f}% too large")
text(X(66), Y(radians(66)) - 14, f'{it("θ")} (radians)', "end", RED)
text(X(78), Y(0.98) - 9, f'sin {it("θ")}', "start", BLUE)
for d in range(0, 91, 30):
    text(X(d), Y0 + 17, f"{d}°", "middle")
for v in range(4):
    text(X(0) - 7, Y(v / 2) + 4, f"{v / 2:.1f}", "end")
text(X(45), Y0 + 40, f'angle {it("θ")}', "middle")
text(X(0) - 40, 18, "restoring force / weight")

TH0 = 60


def X2(d):                           # right plot, degrees
    return 516 + d / 70 * 130


def Y2(v):
    return Y0 - v / 2.2 * (Y0 - Y1)


path(f"M{X2(-70):.1f} {Y1}V{Y0}H{X2(70):.1f}" + "".join(f"M{X2(d):.1f} {Y0}v4" for d in range(-60, 61, 30))
     + "".join(f"M{X2(-70):.1f} {Y2(v / 2):.1f}h-4" for v in range(5)))
path(f"M{X2(-70):.1f} {Y2(1):.1f}H{X2(70):.1f}", INK, 1, "2 3")
curve(lambda d: 3 * cos(radians(d)) - 2 * cos(radians(TH0)), -TH0, TH0, 40, X2, Y2, GREEN)
curve(lambda d: cos(radians(d)), -TH0, TH0, 40, X2, Y2, OCHRE, 2, "7 4")
for d in (-TH0, TH0):
    dot(X2(d), Y2(cos(radians(d))), GREEN)
text(X2(0), Y2(2) - 8, "swinging", "middle", GREEN)
text(X2(0), Y2(1) + 20, "held at rest", "middle", OCHRE)
text(X2(0), Y2(1) - 6, "weight", "middle")
for d in range(-60, 61, 30):
    text(X2(d), Y0 + 17, f"{d}°".replace("-", "−"), "middle")
for v in range(5):
    text(X2(-70) - 7, Y2(v / 2) + 4, f"{v / 2:.1f}", "end")
text(X2(0), Y0 + 40, f'angle {it("θ")} (amplitude 60°)', "middle")
text(X2(-70) - 32, 18, "tension / weight")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
