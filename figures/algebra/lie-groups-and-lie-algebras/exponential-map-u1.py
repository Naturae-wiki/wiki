"""The exponential map of U(1) = SO(2): the Lie algebra is the tangent line at the identity.

The group U(1) of phases e^{i theta} is the unit circle in the complex plane. Its Lie algebra is
the tangent line at the identity 1, made of the numbers i theta. The exponential map wraps the
line onto the circle without stretching: the point i theta goes to e^{i theta}, an arc of length
theta from 1. Shown for theta = pi/4, pi/2 and pi; theta and theta + 2 pi land on the same point.
Used by content/algebra/lie-groups-and-lie-algebras/lie-groups-and-lie-algebras.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/lie-groups-and-lie-algebras/exponential-map-u1.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 560, 380
CX, CY, R = 190, 270, 70       # centre and radius of the unit circle, in pixels
POINTS = [(pi / 4, "π/4", RED, "circle"), (pi / 2, "π/2", BLUE, "square"),
          (pi, "π", GREEN, "triangle")]


def to_px(x, y):
    """Complex-plane coordinates -> pixel coordinates."""
    return round(CX + R * x), round(CY - R * y)


def marker(kind, x, y, color):
    if kind == "circle":
        return f'<circle cx="{x}" cy="{y}" r="6" fill="{color}"/>'
    if kind == "square":
        return f'<rect x="{x - 5}" y="{y - 5}" width="10" height="10" fill="{color}"/>'
    return f'<polygon points="{x},{y - 7} {x - 6},{y + 4} {x + 6},{y + 4}" fill="{color}"/>'


def arc(theta, rho, steps=40):
    """Points of a circle of radius rho (in units of R) from angle 0 to theta."""
    return " ".join("%d,%d" % to_px(rho * cos(theta * k / steps), rho * sin(theta * k / steps))
                    for k in range(steps + 1))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
out.append(f'<g fill="none" stroke="{INK}">')
x_a, _ = to_px(-1.5, 0)
x_b, _ = to_px(1.9, 0)
_, y_a = to_px(0, 1.35)
_, y_b = to_px(0, -1.3)
out.append(f'<path d="M{x_a} {CY}H{x_b}M{CX} {y_a}V{y_b}" stroke-opacity="0.5"/>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" stroke-width="2"/>')
xt, _ = to_px(1, 0)
_, yt_top = to_px(1, 3.35)
_, yt_bot = to_px(1, -1.2)
out.append(f'<path d="M{xt} {yt_bot}V{yt_top}" stroke-width="2" stroke-dasharray="7 4"/>')
for k, (theta, _, color, _) in enumerate(POINTS):
    out.append(f'<polyline points="{arc(theta, 0.84 - 0.12 * k)}" stroke="{color}" '
               f'stroke-width="2.5"/>')
    x1, y1 = to_px(1, theta)
    x2, y2 = to_px(cos(theta), sin(theta))
    out.append(f'<path d="M{x1 - 8} {y1}Q{(x1 + x2) // 2 - 10} {min(y1, y2) - 10} {x2 + 6} {y2 - 6}" '
               f'stroke="{color}" stroke-dasharray="2 3"/>')
out.append("</g>")
for theta, lab, color, kind in POINTS:
    x1, y1 = to_px(1, theta)
    x2, y2 = to_px(cos(theta), sin(theta))
    out.append(marker(kind, x1, y1, color))
    out.append(marker(kind, x2, y2, color))
    out.append(f'<text x="{x1 + 12}" y="{y1 + 4}" fill="{color}">i·{lab}</text>')
offsets = {"π/2": (-8, -10, "end"), "π": (-10, -10, "end")}
for theta, lab, color, _ in POINTS:
    if lab not in offsets:
        continue  # its marker shape matches the one on the tangent line
    x2, y2 = to_px(cos(theta), sin(theta))
    dx, dy, anchor = offsets[lab]
    out.append(f'<text x="{x2 + dx}" y="{y2 + dy}" fill="{color}" text-anchor="{anchor}">'
               f'e^(i·{lab})</text>')
x1, y1 = to_px(1, 0)
out.append(f'<circle cx="{x1}" cy="{y1}" r="4" fill="{INK}"/>')
out.append(f'<text x="{x1 + 10}" y="{y1 + 16}">1 (identity)</text>')
out.append(f'<text x="{xt + 12}" y="{yt_top + 4}">Lie algebra: tangent line iθ</text>')
out.append(f'<text x="{CX - R - 70}" y="{CY + R + 22}">group U(1): unit circle e^(iθ)</text>')
out.append(f'<text x="12" y="24" font-size="11">same marker = same θ;</text>'
           f'<text x="12" y="40" font-size="11">each coloured arc spans the angle θ</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
