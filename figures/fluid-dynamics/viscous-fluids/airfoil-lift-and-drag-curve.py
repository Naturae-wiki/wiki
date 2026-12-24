"""Lift and drag: ideal flow round a wing section, and the drag of an aircraft in level flight.

Left: streamlines round a Joukowsky section at an angle of attack of 8 degrees, from the exact
potential flow with the circulation that makes the stream leave the sharp rear edge smoothly.
Right: drag against speed for the aircraft of the worked example (weight 10.8 kN, area 16 m^2,
span 11 m, zero-lift coefficient 0.030), split into its two parts.
Used by content/fluid-dynamics/viscous-fluids/lift-and-drag.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from cmath import exp, phase
from math import pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 300


def text(x, y, s, color=INK, anchor="middle"):
    return (f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}">{s}</text>')


def arrow(x0, y0, x1, y1, color, w=2.0, s=9):
    n = sqrt((x1 - x0) ** 2 + (y1 - y0) ** 2)
    u, v = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - s * u, y1 - s * v
    return (f'<path d="M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}" stroke="{color}" stroke-width="{w}"/>'
            f'<polygon points="{x1:.1f},{y1:.1f} {bx - .4 * s * v:.1f},{by + .4 * s * u:.1f} '
            f'{bx + .4 * s * v:.1f},{by - .4 * s * u:.1f}" fill="{color}"/>')


def poly(pts, color, w=2.0, dash="", fill="none"):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{p}" stroke="{color}" stroke-width="{w}"{d} fill="{fill}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="none">']

# --- Left: circle -> section by z = zeta + 1/zeta; stream inclined by ALPHA to the chord ---
ALPHA, MU = radians(8), complex(-0.10, 0.08)
R = abs(1 - MU)
TE = phase(1 - MU)                                   # angle of the rear edge on the circle
GAMMA = 4 * pi * R * sin(ALPHA - TE)                 # clockwise circulation, stream speed 1
SCALE, CX, CY = 46, 168, 165


def velocity(q):
    """Complex conjugate velocity dF/dq in the plane of the circle, q measured from its centre."""
    return exp(-1j * ALPHA) - R * R * exp(1j * ALPHA) / q ** 2 + 1j * GAMMA / (2 * pi * q)


def to_page(q):
    zeta = q + MU
    z = (zeta + 1 / zeta) * exp(-1j * ALPHA)         # turn the picture so the stream is horizontal
    return CX + SCALE * z.real, CY - SCALE * z.imag


def to_circle(x, y):
    z = complex((x - CX) / SCALE, (CY - y) / SCALE) * exp(1j * ALPHA)
    root = (z * z - 4) ** 0.5
    a, b = (z + root) / 2, (z - root) / 2
    return max((a - MU, b - MU), key=abs)


def streamline(y):
    q, pts, h = to_circle(10, y), [], 0.04
    while len(pts) < 400:
        x, yy = to_page(q)
        if x > 326:
            break
        pts.append((x, yy))

        def unit(p):
            v = velocity(p).conjugate()
            return v / abs(v)
        k = unit(q)
        q += h * unit(q + h / 2 * k)
    return pts[::5] + pts[-1:]


for y in range(58, 284, 21):
    out.append(poly(streamline(y), BLUE, 1.2))
section = [to_page(R * exp(1j * (TE + 2 * pi * i / 80))) for i in range(81)]
out.append(poly(section, INK, 1.5, fill="#d9d2c5"))
qx, qy = to_page(R * exp(1j * (TE + pi)))
ax, ay = CX - 45, CY - 8                              # about a quarter of the chord from the front
out.append(arrow(ax, ay, ax, ay - 92, RED, 3, 11))
out.append(arrow(ax, ay, ax + 40, ay, GREEN, 3, 11))
out.append(f'<rect x="{ax + 6}" y="{ay - 92}" width="30" height="17" fill="#fbf8f2"/>')
out.append(text(ax + 8, ay - 79, "lift", RED, "start") + text(ax + 25, ay + 30, "drag", GREEN))
out.append(text(168, 20, "Air turned downwards by a wing section"))
out.append(arrow(12, 42, 52, 42, BLUE, 1.6, 8) + text(60, 46, "U", BLUE, "start"))

# --- Right: drag against speed ---
WEIGHT, AREA, SPAN, CD0, RHO = 10791, 16.0, 11.0, 0.030, 1.2


def parasitic(u):
    return 0.5 * RHO * u * u * AREA * CD0


def induced(u):
    return WEIGHT ** 2 / (0.5 * RHO * u * u * pi * SPAN ** 2)


X0, Y0, XR, YT = 392, 244, 644, 40


def px(u):
    return X0 + (u - 20) / 50 * (XR - X0)


def py(d):
    return Y0 - d / 1600 * (Y0 - YT)


out.append(f'<path d="M{X0} {YT}V{Y0}H{XR}" stroke="{INK}"/>')
for u in range(20, 71, 10):
    out.append(f'<path d="M{px(u):.1f} {Y0}v4" stroke="{INK}"/>' + text(px(u), Y0 + 18, u))
for d in range(0, 1601, 400):
    out.append(f'<path d="M{X0 - 4} {py(d):.1f}h4" stroke="{INK}"/>' + text(X0 - 7, py(d) + 5, d, anchor="end"))
for f, color, dash, w, lo in ((parasitic, GREEN, "7 4", 2, 20), (induced, BLUE, "2 4", 2, 26),
                              (lambda u: parasitic(u) + induced(u), RED, "", 2.5, 28)):
    out.append(poly([(px(u), py(f(u))) for u in [lo + (69 - lo) * i / 30 for i in range(31)]
                     if f(u) <= 1600], color, w, dash))
um = sqrt(WEIGHT / (0.5 * RHO * sqrt(CD0 * pi * AREA) * SPAN))
dm = parasitic(um) + induced(um)
out.append(f'<circle cx="{px(um):.1f}" cy="{py(dm):.1f}" r="4.5" fill="{RED}"/>')
out.append(text(px(56), py(1200), "total", RED) + text(px(43), py(1000), "least drag", RED))
out.append(text(px(61), py(560), "parasitic", GREEN) + text(px(60), py(215), "induced", BLUE))
out.append(text((X0 + XR) / 2, 20, "Drag of an aircraft in level flight (N)"))
out.append(text((X0 + XR) / 2, Y0 + 40, "speed (m/s)"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
