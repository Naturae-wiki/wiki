"""Minimum entropy production: where it holds and where it only nearly holds.

Left: power dissipated by two resistors (2 and 4 ohm) in series across 12 V, both at one
temperature, against the voltage of the point between them. Right: temperature along a bar with
ends at 600 K and 300 K and constant conductivity: the true steady state is a straight line, the
profile that minimizes the entropy production is an exponential.
Used by content/thermodynamics/irreversible-thermodynamics/minimum-entropy-production.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/irreversible-thermodynamics/steady-state-minimum.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def text(x, y, s, anchor="start", color=INK, size=12, rot=None):
    """Text at a pixel position; rot turns it about that point."""
    turn = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}"{turn}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}"{style}/>')


def curve(points, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def dot(x, y, color=INK, r=4.5):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def head(x, y, dx, dy, color=INK, s=8):
    """Arrowhead with its tip at (x, y), pointing along (dx, dy)."""
    n = hypot(dx, dy)
    a, b = dx / n * s, dy / n * s
    out.append(f'<polygon points="{x:.1f},{y:.1f} {x - a - b * .45:.1f},{y - b + a * .45:.1f} '
               f'{x - a + b * .45:.1f},{y - b - a * .45:.1f}" fill="{color}"/>')


def write(w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
           f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([svg, *out, "</svg>"]) + "\n",
                                                  encoding="utf-8")

Y0, Y1 = 262, 44
V, R1_, R2_ = 12.0, 2.0, 4.0
L0, L1 = 60, 300


def power(v):
    return (V - v) ** 2 / R1_ + v ** 2 / R2_


def lx(v):
    return L0 + (v - 4) / 8 * (L1 - L0)


def ly(p):
    return Y0 - (p - 20) / 20 * (Y0 - Y1)


path(f"M{L0} {Y1}V{Y0}H{L1}")
curve([(lx(4 + i / 4), ly(power(4 + i / 4))) for i in range(33)], RED, 2.4)
for v in (4, 6, 8, 10, 12):
    path(f"M{lx(v):.1f} {Y0}v5")
    text(lx(v), Y0 + 19, str(v), "middle")
for p in (20, 25, 30, 35, 40):
    path(f"M{L0} {ly(p):.1f}h-5")
    text(L0 - 9, ly(p) + 4, str(p), "end")
path(f"M{lx(8):.1f} {Y0}V{ly(24):.1f}", INK, 1, "4 4")
dot(lx(8), ly(24), RED, 5)
text(lx(8), ly(24) - 28, "steady state", "middle")
text(lx(8), ly(24) - 13, "8 V, 24 W", "middle")
for a, b in ((4.5, 5.5), (11.5, 10.5)):          # the free voltage relaxes towards 8 V
    off = 14 if a < 8 else -14
    xa, ya, xb, yb = lx(a) + off, ly(power(a)), lx(b) + off, ly(power(b))
    curve([(xa, ya), (xb, yb)], BLUE, 1.8)
    head(xb + (xb - xa) * .12, yb + (yb - ya) * .12, xb - xa, yb - ya, BLUE, 9)
text(lx(8), ly(35.5), "charge flows until", "middle", BLUE)
text(lx(8), ly(35.5) + 16, "the currents match", "middle", BLUE)
text((L0 + L1) / 2, Y0 + 40, "voltage of the middle point (V)", "middle")
text(20, (Y0 + Y1) / 2, "power dissipated (W)", "middle", rot=-90)
text((L0 + L1) / 2, 22, "constant coefficients: exact", "middle", size=13)

R0, R1 = 402, 640
TH, TC = 600.0, 300.0


def rx(f):
    return R0 + f * (R1 - R0)


def ry(t):
    return Y0 - (t - 250) / 400 * (Y0 - Y1)


path(f"M{R0} {Y1}V{Y0}H{R1}")
curve([(rx(0), ry(TH)), (rx(1), ry(TC))], RED, 2.4)
curve([(rx(i / 20), ry(TH * (TC / TH) ** (i / 20))) for i in range(21)], BLUE, 2.2, "7 4")
for t in (300, 400, 500, 600):
    path(f"M{R0} {ry(t):.1f}h-5")
    text(R0 - 9, ry(t) + 4, str(t), "end")
for f, s in ((0, "0"), (0.5, "½"), (1, "1")):
    path(f"M{rx(f):.1f} {Y0}v5")
    text(rx(f), Y0 + 19, s, "middle")
text(rx(0.47), ry(535), "real steady state", color=RED)
text(rx(0.47), ry(535) + 16, "(Fourier, k constant)", color=RED)
text(rx(0.42), ry(382) + 14, "least entropy", "end", BLUE)
text(rx(0.42), ry(382) + 30, "production", "end", BLUE)
text((R0 + R1) / 2, Y0 + 40, "position along the bar, x/ℓ", "middle")
text(R0 - 44, (Y0 + Y1) / 2, "temperature (K)", "middle", rot=-90)
text((R0 + R1) / 2, 22, "constant conductivity: only close", "middle", size=13)
write(660, 312)
