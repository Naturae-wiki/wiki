"""Velocity against propellant burnt for a one-stage and a two-stage rocket of equal mass.

Both have 100 t at launch, 3 t of payload, exhaust speed 3.5 km/s and stages that are 10 percent
structure. The first stage takes the total from 100 t to 100 * sqrt(0.03) t. No gravity or drag.
Used by content/mechanics/newtonian-dynamics/rocket-equation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/rocket-staging.py
"""
from math import log, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 660, 330
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def line(d, color=INK, w=1.5, dash="", fill="none"):
    """SVG path."""
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}"{style}/>')


def text(x, y, s, color=INK, anchor="start", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def poly(points):
    """Path through a list of pixel points."""
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)

M0, PAYLOAD, VEX, STRUCT = 100.0, 3.0, 3.5, 0.10
X0, X1, Y0, Y1 = 62, 560, 272, 24
upper = M0 * sqrt(PAYLOAD / M0)                    # second stage plus payload
fuel1 = (1 - STRUCT) * (M0 - upper)
fuel2 = (1 - STRUCT) * (upper - PAYLOAD)
fuel = (1 - STRUCT) * (M0 - PAYLOAD)               # single stage: the same total


def px(p):
    return X0 + p / 100 * (X1 - X0)


def py(v):
    return Y0 - v / 10.5 * (Y0 - Y1)


def single(p):
    return VEX * log(M0 / (M0 - p))


def second(p):
    """Velocity after a total of p tonnes burnt, second stage running."""
    return single(fuel1) + VEX * log(upper / (upper - (p - fuel1)))


for v in range(0, 11, 2):
    line(f"M{X0} {py(v):.1f}h-5")
    text(X0 - 9, py(v) + 4, v, INK, "end")
for p in range(0, 101, 20):
    line(f"M{px(p):.1f} {Y0}v5")
    text(px(p), Y0 + 19, p, INK, "middle")
line(f"M{X0} {Y1}V{Y0}H{X1}")
text((X0 + X1) / 2, Y0 + 42, "propellant burnt (t)", INK, "middle")
text(0, 0, "velocity gained (km/s)", INK, "middle", f' transform="translate(18 {(Y0 + Y1) / 2:.0f}) rotate(-90)"')
line(f"M{X0} {py(9.4):.1f}H{X1}", GREEN, 1.5, "2 3")
text(X0 + 10, py(9.4) - 7, "needed for low Earth orbit, losses included: 9.4", GREEN)
line(poly([(px(p), py(single(p))) for p in [fuel1 * i / 30 for i in range(31)]]), INK, 2.5)
line(poly([(px(p), py(single(p))) for p in [fuel1 + (fuel - fuel1) * i / 20 for i in range(21)]]), BLUE, 2.2, "7 4")
line(poly([(px(p), py(second(p))) for p in [fuel1 + fuel2 * i / 20 for i in range(21)]]), RED, 2.5)
x, y = px(fuel1), py(single(fuel1))
out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{INK}"/>')
text(x - 12, y - 18, "first stage empty:", INK, "end")
text(x - 12, y - 3, f"{(M0 - upper) * STRUCT:.1f} t of tanks dropped", INK, "end")
xe = px(fuel)
out.append(f'<circle cx="{xe:.1f}" cy="{py(second(fuel)):.1f}" r="5" fill="{RED}"/>')
out.append(f'<rect x="{xe - 4.5:.1f}" y="{py(single(fuel)) - 4.5:.1f}" width="9" height="9" fill="{BLUE}"/>')
text(xe + 12, py(second(fuel)) + 16, f"two stages: {second(fuel):.1f}", RED)
text(xe + 12, py(single(fuel)) + 4, f"one stage: {single(fuel):.1f}", BLUE)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
