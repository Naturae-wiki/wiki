"""Creeping (Stokes) flow past a sphere.

Left: streamlines in a plane through the axis, equally spaced far away, from Stokes' solution,
with the force per unit area on the surface, which is the same everywhere. Right: speed of the
fluid beside the sphere against the distance from its centre, for Stokes flow and for ideal
potential flow.
Used by content/fluid-dynamics/viscous-fluids/stokes-flow.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import cos, hypot, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330


def stream(x, y):
    """Stream function divided by U, for a sphere of radius 1."""
    r = hypot(x, y)
    return y * y * (.5 - .75 / r + .25 / r ** 3)


def height(x, psi):
    """Distance from the axis at which the stream function has the value psi."""
    lo, hi = (sqrt(1 - x * x) if abs(x) < 1 else 1e-9), 20.0
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if stream(x, mid) < psi else (lo, mid)
    return lo


def text(x, y, s, color=INK, anchor="middle", size=13):
    return (f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}" '
            f'font-size="{size}">{s}</text>')


def head(x, y, color, s=9):
    return f'<polygon points="{x:.1f},{y:.1f} {x - s:.1f},{y - .4 * s:.1f} {x - s:.1f},{y + .4 * s:.1f}" fill="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" fill="none">']

# --- Left ---
XC, YC, S = 160, 165, 44
out.append(text(XC, 18, "Slow flow past a sphere"))
for far in (.45, .9, 1.35, 1.8):             # psi = far^2 / 2
    psi = far ** 2 / 2
    xs = [i * .2 - 3.4 for i in range(35)]
    ys = [height(x, psi) for x in xs]
    for sgn in (1, -1):
        pts = " ".join(f"{XC + S * x:.1f},{YC - sgn * S * y:.1f}" for x, y in zip(xs, ys))
        out.append(f'<polyline points="{pts}" stroke="{BLUE}" stroke-width="1.6"/>')
        out.append(head(XC + S * -2.3, YC - sgn * S * height(-2.35, psi), BLUE, 8))
out.append(f'<circle cx="{XC}" cy="{YC}" r="{S}" fill="{INK}" fill-opacity=".15" stroke="{INK}" '
           f'stroke-width="2"/>')
for i in range(8):
    t = pi / 8 + i * pi / 4
    x, y = XC + S * cos(t), YC - S * sin(t)
    out.append(f'<path d="M{x:.1f} {y:.1f}h20" stroke="{RED}" stroke-width="2.4"/>' + head(x + 27, y, RED, 9))
out.append(text(XC, 318, "force per unit area on the sphere: 3ηU/2a", RED))

# --- Right: speed beside the sphere ---
XL, XR, YB, YT, RM = 382, 640, 262, 44, 8


def px(r):
    return XL + r / RM * (XR - XL)


def py(v):
    return YB - v / 1.6 * (YB - YT)


out.append(text(511, 18, "Speed beside the sphere"))
out.append(f'<rect x="{XL}" y="{YT}" width="{px(1) - XL:.1f}" height="{YB - YT}" fill="{INK}" '
           f'fill-opacity=".15"/>')
out.append(f'<path d="M{XL} {YT}V{YB}H{XR}' + "".join(f"M{px(u):.1f} {YB}v4" for u in range(0, 9, 2))
           + "".join(f"M{XL} {py(v):.1f}h-4" for v in (0, .5, 1, 1.5)) + f'" stroke="{INK}"/>')
out.append(f'<path d="M{px(1):.1f} {py(1):.1f}H{XR}" stroke="{INK}" stroke-dasharray="2 4"/>')
rs = [1 + (i / 36) ** 1.6 * 7 for i in range(37)]
for fn, col, dash in ((lambda r: 1 - .75 / r - .25 / r ** 3, RED, ""),
                      (lambda r: 1 + .5 / r ** 3, BLUE, ' stroke-dasharray="7 4"')):
    pts = " ".join(f"{px(r):.1f},{py(fn(r)):.1f}" for r in rs)
    out.append(f'<polyline points="{pts}" stroke="{col}" stroke-width="2.2"{dash}/>')
out.append(text(px(3.2), py(.6), "Stokes flow", RED, "start"))
out.append(text(px(1.9), py(1.2), "ideal fluid", BLUE, "start"))
for u in range(0, 9, 2):
    out.append(text(px(u), YB + 19, u))
for v in ("0", "0.5", "1", "1.5"):
    out.append(text(XL - 8, py(float(v)) + 5, v, INK, "end"))
out.append(text((XL + XR) / 2, YB + 42, "distance from centre / radius"))
out.append(f'<text transform="translate(343 {(YB + YT) / 2:.0f}) rotate(-90)" text-anchor="middle" '
           f'font-size="13" fill="{INK}">speed / U</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
