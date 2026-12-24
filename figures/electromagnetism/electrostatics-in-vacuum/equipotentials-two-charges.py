"""Equipotentials and field lines of +3 nC and -1 nC, 10 cm apart, and the potential on the axis.

Left: equipotentials traced numerically (Runge-Kutta along the direction perpendicular to E),
labelled in volts, with field lines from 12 directions around the positive charge.
Right: phi(x) on the line through the charges, with its zeros and the point where E = 0.
Used by content/electromagnetism/electrostatics-in-vacuum/electric-potential.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electrostatics-in-vacuum/equipotentials-two-charges.py
"""
from math import cos, hypot, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330
K = 1 / (4 * pi * 8.8541878188e-12) * 1e-9 / 0.01  # volts, for charge in nC and distance in cm
CHARGES = [(0.0, 3.0), (10.0, -1.0)]               # x (cm), charge (nC)
OX, OY, S = 142, 160, 8.8                          # pixel of the positive charge, pixels per cm
LEFT, RIGHT, TOP, BOTTOM = 6, 322, 12, 308


def phi(x, y=0.0):
    return K * sum(q / hypot(x - a, y) for a, q in CHARGES)


def field_dir(x, y):
    ex = sum(q * (x - a) / hypot(x - a, y) ** 3 for a, q in CHARGES)
    ey = sum(q * y / hypot(x - a, y) ** 3 for a, q in CHARGES)
    e = hypot(ex, ey)
    return ex / e, ey / e


def step(x, y, h, turn):
    """One Runge-Kutta step along E, or perpendicular to it if turn is true."""
    def f(a, b):
        u, v = field_dir(a, b)
        return (-v, u) if turn else (u, v)
    k1 = f(x, y)
    k2 = f(x + h / 2 * k1[0], y + h / 2 * k1[1])
    k3 = f(x + h / 2 * k2[0], y + h / 2 * k2[1])
    k4 = f(x + h * k3[0], y + h * k3[1])
    return (x + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]),
            y + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]))


def equipotential(v):
    """Upper half of the closed equipotential of v volts that crosses the axis between the charges."""
    lo, hi = 1e-6, 10 - 1e-6
    while hi - lo > 1e-9:
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if phi(mid) > v else (lo, mid)
    x, y = step(lo, 0.0, 0.02, True)
    pts = [(lo, 0.0), (x, y)]
    while y > 0:
        x, y = step(x, y, 0.02, True)
        pts.append((x, y))
        assert abs(phi(x, y) - v) < 0.5
    return pts


def text(x, y, s, color=INK, anchor="start"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def poly(pix, style):
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pix)}" fill="none" {style}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       f'<clipPath id="p"><rect x="{LEFT}" y="{TOP}" width="{RIGHT - LEFT}" height="{BOTTOM - TOP}"/></clipPath>',
       '<g clip-path="url(#p)">']
for i in range(12):
    a = (i + 0.5) * pi / 6
    x, y = 1.0 * cos(a), 1.0 * sin(a)
    pix = [(OX + S * x, OY - S * y)]
    for n in range(1, 4000):
        x, y = step(x, y, 0.05, False)
        if n % 16 == 0:
            pix.append((OX + S * x, OY - S * y))
        if hypot(x - 10, y) < 0.9 or hypot(x, y) > 28:
            break
    out.append(poly(pix, f'stroke="{INK}" stroke-width="1" stroke-dasharray="4 3"'))
labels = []
for v in (400, 200, 150, 0, -100):
    pts = equipotential(v)
    n = max(1, len(pts) // 45)
    half = pts[::n] + [pts[-1]]
    loop = half + [(x, -y) for x, y in reversed(half)]
    color = RED if v > 0 else BLUE if v < 0 else INK
    out.append(poly([(OX + S * x, OY - S * y) for x, y in loop],
                    f'stroke="{color}" stroke-width="{2.6 if v == 0 else 1.8}"'))
    top = max(pts, key=lambda p: p[1])
    if v < 0:                             # small loop: label outside, with a leader line
        xe = OX + S * pts[-1][0]
        out.append(f'<path d="M{xe:.1f} {OY}h30" stroke="{color}" stroke-width="0.9"/>')
        labels.append((xe + 48, OY, f"−{-v}", color))
    else:
        labels.append((OX + S * top[0], OY - S * top[1], f"{v}", color))
out.append("</g>")
for x, y, s, color in labels:
    w = 9 * len(s) + 4
    out.append(f'<rect x="{x - w / 2:.1f}" y="{y - 8:.1f}" width="{w}" height="16" fill="#fff" fill-opacity="0.92"/>')
    out.append(text(x, y + 4.7, s, color, "middle"))
for x, color, plus in ((OX, RED, 1), (OX + 10 * S, BLUE, 0)):
    v = f"M{x} {OY - 4}v8" if plus else ""
    out.append(f'<circle cx="{x}" cy="{OY}" r="7.5" fill="{color}"/>'
               f'<path d="M{x - 4} {OY}h8{v}" stroke="#fff" stroke-width="2"/>')

# --- Right: potential on the axis ---
X0, X1, YB, YT = 396, 646, 280, 22
VMIN, VMAX, XMIN, XMAX = -300, 500, -10, 30


def px(x):
    return X0 + (x - XMIN) / (XMAX - XMIN) * (X1 - X0)


def py(v):
    return YB - (v - VMIN) / (VMAX - VMIN) * (YB - YT)


out.append(f'<path d="M{X0} {YT}V{YB}H{X1}' + "".join(f"M{px(x):.1f} {YB}v4" for x in range(-10, 31, 10))
           + "".join(f"M{X0} {py(v):.1f}h-4" for v in range(-200, 401, 200)) + f'" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{X0} {py(0):.1f}H{X1}M{px(0):.1f} {YT}V{YB}M{px(10):.1f} {YT}V{YB}" stroke="{INK}" '
           'stroke-width="0.8" stroke-dasharray="2 4"/>')
xs = [XMIN + i * 0.05 for i in range(801)]
run = []
for x in xs + [None]:
    ok = x is not None and min(abs(x), abs(x - 10)) > 1e-6 and VMIN <= phi(x) <= VMAX
    if ok:
        run.append((px(x), py(phi(x))))
    elif run:
        out.append(poly(run[::6] + [run[-1]], f'stroke="{RED}" stroke-width="2.2"'))
        run = []
x0 = 10 * sqrt(3) / (sqrt(3) - 1)
for x in (7.5, 15):
    out.append(f'<circle cx="{px(x):.1f}" cy="{py(0):.1f}" r="4" fill="#fff" stroke="{INK}" stroke-width="1.8"/>')
out.append(f'<rect x="{px(x0) - 4:.1f}" y="{py(phi(x0)) - 4:.1f}" width="8" height="8" fill="{INK}"/>')
out.append(text(px(x0) + 8, py(phi(x0)) - 32, "E = 0", anchor="middle"))
out.append(text(px(x0) + 8, py(phi(x0)) - 16, "φ = 48 V", anchor="middle"))
out.append(text(px(15) + 4, py(0) + 22, "φ = 0"))
out.append(text(px(0), YT - 6, "+3 nC", RED, "middle") + text(px(10), YT - 6, "−1 nC", BLUE, "middle"))
for x in range(-10, 31, 10):
    out.append(text(px(x), YB + 18, f"{x}".replace("-", "−"), anchor="middle"))
for v in range(-200, 401, 200):
    out.append(text(X0 - 8, py(v) + 4.5, f"{v}".replace("-", "−"), anchor="end"))
out.append(text((X0 + X1) / 2, YB + 38, "position on the axis, x (cm)", anchor="middle"))
out.append(f'<text transform="translate(346 {(YB + YT) / 2}) rotate(-90)" text-anchor="middle">potential φ (V)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
