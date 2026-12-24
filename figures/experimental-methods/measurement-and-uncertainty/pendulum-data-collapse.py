"""Dimensional analysis of the pendulum: four curves become one.

Left: exact period T of four pendulums (different length l and gravity g) against the amplitude
theta0. Right: the dimensionless period T sqrt(g / l) of the same four pendulums: all the points
fall on a single curve. The period is computed from the arithmetic-geometric mean,
T sqrt(g / l) = 2 pi / agm(1, cos(theta0 / 2)).
Used by content/experimental-methods/measurement-and-uncertainty/dimensional-analysis.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/experimental-methods/measurement-and-uncertainty/pendulum-data-collapse.py
"""
from math import cos, pi, radians, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 344
Y0, Y1 = 280, 44                       # bottom and top of both plots
WIDTH, A_MAX = 212, 120                # plot width in pixels, largest amplitude in degrees
XL, XR = 58, 418                       # left edges of the plots
EARTH, MOON = 9.81, 1.62
# length (m), gravity (m/s^2), label, colour, marker (shape is a second cue besides colour)
PENDULUMS = [(1.0, MOON, "1 m, Moon", RED, "circle"), (2.0, EARTH, "2 m, Earth", BLUE, "square"),
             (1.0, EARTH, "1 m, Earth", GREEN, "triangle"), (0.25, EARTH, "0.25 m, Earth", OCHRE, "diamond")]


def reduced_period(deg):
    """T sqrt(g / l) for an amplitude in degrees."""
    a, b = 1.0, cos(radians(deg) / 2)
    while abs(a - b) > 1e-14:
        a, b = (a + b) / 2, sqrt(a * b)
    return 2 * pi / a


def marker(kind, x, y, color):
    if kind == "circle":
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{color}"/>'
    if kind == "square":
        return f'<rect x="{x - 4:.1f}" y="{y - 4:.1f}" width="8" height="8" fill="{color}"/>'
    if kind == "triangle":
        return f'<path d="M{x:.1f} {y - 5.5:.1f}l5 9h-10z" fill="{color}"/>'
    return f'<path d="M{x:.1f} {y - 5.5:.1f}l5 5.5l-5 5.5l-5 -5.5z" fill="{color}"/>'


def row(v, vmax):
    return Y0 - v / vmax * (Y0 - Y1)


def col(x0, deg):
    return x0 + deg / A_MAX * WIDTH


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
T_MAX, C_MAX = 7.0, 10.0
for x0, vmax, step, title, label in (
        (XL, T_MAX, 1, "Four pendulums", "period (s)"),
        (XR, C_MAX, 2, "One curve", "period × √(g/l), a pure number")):
    out.append(f'<path d="M{x0} {Y1 - 6}V{Y0}H{x0 + WIDTH + 6}" fill="none" stroke="{INK}"/>')
    values = range(0, int(vmax) + 1, step)
    ticks = "".join(f"M{x0} {row(v, vmax):.1f}h-5" for v in values)
    ticks += "".join(f"M{col(x0, a):.1f} {Y0}v5" for a in range(0, 121, 30))
    out.append(f'<path d="{ticks}" stroke="{INK}"/><g text-anchor="middle">')
    for v in values:
        out.append(f'<text x="{x0 - 15}" y="{row(v, vmax) + 5:.1f}">{v}</text>')
    for a in range(0, 121, 30):
        out.append(f'<text x="{col(x0, a):.1f}" y="{Y0 + 19}">{a}°</text>')
    out.append(f'<text x="{x0 + WIDTH / 2}" y="22" font-size="15">{title}</text>')
    out.append(f'<text x="{x0 + WIDTH / 2}" y="{Y0 + 42}">amplitude of the swing</text>')
    out.append(f'<text transform="translate({x0 - 36} {(Y0 + Y1) / 2}) rotate(-90)">{label}</text></g>')

curve = " ".join(f"{col(XR, a):.1f},{row(reduced_period(a), C_MAX):.1f}" for a in range(0, 121, 5))
out.append(f'<polyline points="{curve}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
for i, (l, g, label, color, kind) in enumerate(PENDULUMS):
    scale = sqrt(l / g)
    pts = " ".join(f"{col(XL, a):.1f},{row(scale * reduced_period(a), T_MAX):.1f}"
                   for a in range(0, 121, 5))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="1.5"/>')
    for a in range(5 + 7 * i, 121, 28):          # different amplitudes for each pendulum
        out.append(marker(kind, col(XL, a), row(scale * reduced_period(a), T_MAX), color))
        out.append(marker(kind, col(XR, a), row(reduced_period(a), C_MAX), color))
    out.append(f'<text x="{col(XL, 4):.1f}" y="{row(scale * 2 * pi, T_MAX) - 14:.1f}" '
               f'fill="{color}">{label}</text>')
y2 = row(2 * pi, C_MAX)
out.append(f'<path d="M{XR} {y2:.1f}H{XR + WIDTH}" stroke="{INK}" stroke-dasharray="4 4"/>')
out.append(f'<text x="{XR + WIDTH - 4}" y="{y2 + 19:.1f}" text-anchor="end">2π (small swings)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
