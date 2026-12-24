"""Joule power against resistance at fixed current and at fixed voltage, and loss in a power line.

Left: P = R I^2 for a resistor carrying a fixed 2 A, and P = V^2 / R for one connected to a fixed
12 V; the curves cross where V = R I, at 6 ohm and 24 W.
Right: fraction of 10 MW fed into a line of resistance 5 ohm that is lost as heat, against the
voltage at the sending end, on logarithmic axes: a straight line of slope -2.
Used by content/electromagnetism/electric-current/joule-heating.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electric-current/power-against-resistance-and-line-loss.py
"""
from math import log10
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 320
Y0, Y1 = 260, 30
XL, XR = 55, 320                 # left plot: R from 0 to 18 ohm, P from 0 to 75 W
XA, XB = 440, 655                # right plot: V from 10 to 1000 kV, loss from 1e-5 to 1
R_MAX, P_MAX, CURRENT, VOLTAGE = 18.0, 75.0, 2.0, 12.0
POWER, R_LINE = 1e7, 5.0


def px(r):
    return XL + r / R_MAX * (XR - XL)


def py(p):
    return Y0 - p / P_MAX * (Y0 - Y1)


def loss(volts):
    """Fraction of the power entering the line that is turned into heat in it."""
    return (POWER / volts) ** 2 * R_LINE / POWER


def lx(volts):
    return XA + (log10(volts) - 4) / 2 * (XB - XA)


def poly(pts, extra):
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" {extra}/>'


def ly(f):
    """Loss fraction -> pixel row: 1 at the top, 1e-5 at the bottom."""
    return Y1 - log10(f) / 5 * (Y0 - Y1)


r_cross = VOLTAGE / CURRENT
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">',
       f'<path d="M{XL} {Y1}V{Y0}H{XR}M{XA} {Y1}V{Y0}H{XB}"/>']
ticks = "".join(f"M{px(r):.1f} {Y0}v5" for r in range(0, 19, 3))
ticks += "".join(f"M{XL} {py(p):.1f}h-5" for p in range(0, 76, 25))
ticks += "".join(f"M{lx(10.0 ** d):.1f} {Y0}v5" for d in (4, 5, 6))
ticks += "".join(f"M{XA} {ly(10.0 ** d):.1f}h-5" for d in range(-5, 1))
out.append(f'<path d="{ticks}"/>')
out.append(poly([(px(0), py(0)), (px(R_MAX), py(R_MAX * CURRENT ** 2))],
                f'stroke="{RED}" stroke-width="2.5" stroke-dasharray="8 4"'))
r_first = VOLTAGE ** 2 / P_MAX
rs = [r_first + (R_MAX - r_first) * (i / 60) ** 1.5 for i in range(61)]
out.append(poly([(px(r), py(VOLTAGE ** 2 / r)) for r in rs], f'stroke="{BLUE}" stroke-width="2.5"'))
out.append(poly([(lx(v), ly(loss(v))) for v in (1e4, 1e6)], f'stroke="{BLUE}" stroke-width="2.5"'))
out.append("</g>")
out.append(f'<circle cx="{px(r_cross):.1f}" cy="{py(VOLTAGE * CURRENT):.1f}" r="4.5"/>')
for v in (1e4, 1e5):
    out.append(f'<circle cx="{lx(v):.1f}" cy="{ly(loss(v)):.1f}" r="4.5"/>')

out.append('<g text-anchor="middle">')
for r in range(0, 19, 3):
    out.append(f'<text x="{px(r):.1f}" y="{Y0 + 19}">{r}</text>')
for v, label in ((1e4, "10"), (1e5, "100"), (1e6, "1000")):
    out.append(f'<text x="{lx(v):.1f}" y="{Y0 + 19}">{label}</text>')
mid = (Y0 + Y1) / 2
out.append(f'<text x="{(XL + XR) / 2}" y="{Y0 + 42}">resistance R (Ω)</text>')
out.append(f'<text x="{(XA + XB) / 2}" y="{Y0 + 42}">line voltage (kV)</text>')
out.append(f'<text transform="translate(16 {mid}) rotate(-90)">power P (W)</text>')
out.append(f'<text transform="translate(372 {mid}) rotate(-90)">fraction of power lost</text>')
out.append('</g><g text-anchor="end">')
for p in range(0, 76, 25):
    out.append(f'<text x="{XL - 9}" y="{py(p) + 4.5:.1f}">{p}</text>')
for d, label in zip(range(0, -6, -1), ("100%", "10%", "1%", "0.1%", "0.01%", "0.001%")):
    out.append(f'<text x="{XA - 9}" y="{ly(10.0 ** d) + 4.5:.1f}">{label}</text>')
out.append("</g>")
out.append(f'<text x="{px(3.2):.1f}" y="{py(66):.1f}" fill="{BLUE}">fixed voltage, 12 V</text>')
out.append(f'<text x="{px(18):.1f}" y="{py(30):.1f}" text-anchor="end" fill="{RED}">'
           'fixed current, 2 A</text>')
out.append(f'<text x="{lx(1e4) + 12:.1f}" y="{ly(loss(1e4)) - 2:.1f}">50%</text>')
out.append(f'<text x="{lx(1e5) + 12:.1f}" y="{ly(loss(1e5)) - 2:.1f}">0.5%</text>')
out.append("</svg>")

if __name__ == "__main__":
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
