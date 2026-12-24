"""Sausage, kink and flute distortions of a plasma column, and the growth rate of the kink.

Left: outlines computed from r = a (1 + 0.3 cos kz) for the sausage, axis shift 0.8 a cos kz for
the kink, and r = a (1 + 0.13 cos 8 phi) for the flutes, with rings of the azimuthal field drawn
at equal steps along the axis of the column. Right: growth rate of the kink from
(gamma a / v)^2 = 2 x (1 - x), x = k a Bz / Btheta, for a long uniform-current column.
Used by content/plasma-physics/waves-and-instabilities/mhd-instabilities.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 350
X0, LEN, A = 25, 290, 20       # left panels: start, length, column radius in pixels


def text(x, y, s, anchor="middle", color=INK, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


def arrow(x0, y0, x1, y1, color):
    n = sqrt((x1 - x0) ** 2 + (y1 - y0) ** 2)
    u, v = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 8 * u, y1 - 8 * v
    return (f'<path d="M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}" stroke="{color}" stroke-width="2.4"/>'
            f'<path d="M{x1:.1f} {y1:.1f}L{bx - 4.5 * v:.1f} {by + 4.5 * u:.1f}L{bx + 4.5 * v:.1f} '
            f'{by - 4.5 * u:.1f}z" fill="{color}"/>')


def column(yc, axis, slope, radius):
    """Shaded column with the given axis shift, its slope and its radius, plus field rings."""
    up, down, rings = [], [], []
    for i in range(61):
        s = LEN * i / 60
        n = sqrt(1 + slope(s) ** 2)
        cx, cy, r = X0 + s, yc - axis(s), radius(s)
        dx, dy = -slope(s) * r / n, -r / n          # unit normal to the axis, times r
        up.append((cx + dx, cy + dy))
        down.append((cx - dx, cy - dy))
        if i % 3 == 1:
            rings.append(f"M{cx + dx:.1f} {cy + dy:.1f}L{cx - dx:.1f} {cy - dy:.1f}")
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in up + down[::-1])
    return (f'<polygon points="{pts}" fill="{RED}" fill-opacity="0.16" stroke="{RED}" '
            f'stroke-width="1.8"/><path d="{"".join(rings)}" stroke="{BLUE}" stroke-width="1.3"/>')


K = 2 * pi / 145
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
Y1, Y2, Y3 = 72, 172, 290
o.append(text(X0, 26, "sausage", "start"))
o.append(column(Y1, lambda s: 0, lambda s: 0, lambda s: A * (1 + 0.3 * cos(K * s))))
for s in (72.5, 217.5):
    o.append(arrow(X0 + s, Y1 - 42, X0 + s, Y1 - 17, INK) + arrow(X0 + s, Y1 + 42, X0 + s, Y1 + 17, INK))
o.append(text(X0, 128, "kink", "start"))
B = 0.8 * A
o.append(column(Y2, lambda s: -B * cos(K * s), lambda s: B * K * sin(K * s), lambda s: A))
for s, d in ((72.5, 1), (145, -1), (217.5, 1)):
    o.append(arrow(X0 + s, Y2 + d * 32, X0 + s, Y2 + d * 7, INK))
o.append(text(X0, 250, "flutes", "start") + text(X0, 268, "(cross-section)", "start"))
pts = " ".join(f"{205 + 38 * (1 + 0.13 * cos(8 * t)) * cos(t):.1f},{Y3 + 38 * (1 + 0.13 * cos(8 * t)) * sin(t):.1f}"
               for t in (2 * pi * i / 96 for i in range(96)))
o.append(f'<polygon points="{pts}" fill="{RED}" fill-opacity="0.16" stroke="{RED}" stroke-width="1.8"/>')
o.append(f'<circle cx="205" cy="{Y3}" r="38" fill="none" stroke="{INK}" stroke-dasharray="3 4"/>')
# --- right: growth rate of the kink ---
P0, P1, Q0, Q1 = 405, 640, 275, 45


def px(x):
    return P0 + x / 1.4 * (P1 - P0)


def py(g):
    return Q0 - g / 0.8 * (Q0 - Q1)


o.append(f'<path d="M{P0} {Q1}V{Q0}H{P1}" fill="none" stroke="{INK}"/>')
for x in (0, 0.5, 1):
    o.append(f'<path d="M{px(x):.1f} {Q0}v4" stroke="{INK}"/>' + text(px(x), Q0 + 18, f"{x:g}"))
for g in (0, 0.2, 0.4, 0.6, 0.8):
    o.append(f'<path d="M{P0} {py(g):.1f}h-4" stroke="{INK}"/>' + text(P0 - 8, py(g) + 5, f"{g:g}", "end"))
xs = [(1 - cos(pi * i / 60)) / 2 for i in range(61)]
o.append('<polyline points="' + " ".join(f"{px(x):.1f},{py(sqrt(max(0, 2 * x * (1 - x)))):.1f}" for x in xs)
         + f'" fill="none" stroke="{RED}" stroke-width="2.4"/>')
o.append(f'<path d="M{px(1):.1f} {Q0}H{P1}" stroke="{BLUE}" stroke-width="4"/>')
o.append(text(px(1.2), Q0 - 12, "stable", color=BLUE) + text(px(0.5), py(0.3), "kink unstable", color=RED))
o.append(text((P0 + P1) / 2, 318, "wavenumber, k a Bz / Bθ"))
o.append(text(0, 0, "growth rate, in units of vθ / a", extra=' transform="translate(362 160) rotate(-90)"'))
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
