"""Geostrophic balance, the effect of friction, and the thermal wind (northern hemisphere, 45 deg).

Left: seen from above, forces on moving air with the pressure falling northwards. Without friction
the pressure force G and the Coriolis force cancel and the air moves along the isobars. With a drag
of k = f/2 per unit velocity the wind solves G + Coriolis + drag = 0: it is slower and turned by
arctan(k/f) = 27 degrees towards low pressure. Arrow lengths and angles are computed.
Right: heights of pressure surfaces, z = (R T / g) ln(1000 hPa / p), over a column temperature falling
by 30 K in 3000 km from 265 K, with the westerly wind (R / f) (30 K / 3000 km) ln(1000 hPa / p).
Used by content/geophysics/atmosphere-and-ocean/atmospheric-dynamics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geophysics/atmosphere-and-ocean/geostrophic-and-thermal-wind.py
"""
from math import atan, atan2, cos, degrees, hypot, log, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#8a5c17"
W, H = 700, 400
F = 2 * 7.2921e-5 * sin(pi / 4)
RD, GRAV = 287.0, 9.81
T_WARM, DROP, LENGTH = 265.0, 30.0, 3.0e6


def arrow(x, y, dx, dy, color, width=2.4, dash=""):
    """Arrow from (x, y) with components dx right and dy up, in pixels."""
    a, n = atan2(-dy, dx), hypot(dx, dy)
    ex, ey = x + dx, y - dy
    bx, by = x + dx * (n - 9) / n, y - dy * (n - 9) / n
    head = (f"{ex:.1f},{ey:.1f} {bx - 4.5 * sin(a):.1f},{by + 4.5 * cos(a):.1f} "
            f"{bx + 4.5 * sin(a):.1f},{by - 4.5 * cos(a):.1f}")
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x:.1f} {y:.1f}L{bx:.1f} {by:.1f}" stroke="{color}" stroke-width="{width}"{d}/>'
            f'<polygon points="{head}" fill="{color}"/>')


def text(x, y, s, color=INK, anchor="start"):
    return f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: two force diagrams, one above the other ---
PUSH, SPEED = 58, 105           # pixels for the force G and for the geostrophic speed
for y0, drag, title in ((108, 0.0, "no friction"), (288, 0.5, "with friction")):
    for dy in (-66, 66):
        out.append(f'<path d="M20 {y0 + dy}H290" stroke="{INK}" stroke-opacity="0.45"/>')
    out.append(text(24, y0 - 73, "LOW pressure") + text(24, y0 + 83, "HIGH pressure"))
    out.append(text(290, y0 - 73, title, INK, "end"))
    turn, v = atan(drag), 1 / hypot(1, drag)       # angle to the isobars, speed / geostrophic speed
    x0 = 120
    out.append(arrow(x0, y0, SPEED * v * cos(turn), SPEED * v * sin(turn), INK, 3.4))
    out.append(arrow(x0, y0, 0, PUSH, RED))
    out.append(arrow(x0, y0, PUSH * v * sin(turn), -PUSH * v * cos(turn), BLUE, dash="6 3"))
    if drag:
        out.append(arrow(x0, y0, -drag * PUSH * v * cos(turn), -drag * PUSH * v * sin(turn),
                         OCHRE, dash="2 2"))
        out.append(text(x0 - 32, y0 + 26, "drag", OCHRE, "end"))
    out.append(f'<circle cx="{x0}" cy="{y0}" r="4" fill="{INK}"/>')
    out.append(text(x0 - 8, y0 - 34, "pressure force", RED, "end"))
    out.append(text(x0 + 34, y0 + 52, "Coriolis force", BLUE))
    out.append(text(x0 + SPEED * v * cos(turn) + 7, y0 - SPEED * v * sin(turn) + 5, "wind"))

# --- Right: tilted pressure surfaces and wind growing with height ---
X0, X1, YB, YT = 392, 640, 330, 40


def zy(z):
    return YB - z / 10000 * (YB - YT)


out.append(f'<g fill="none" stroke="{INK}"><path d="M{X0} {YT}V{YB}H{X1}"/>')
out.append('<path d="' + "".join(f"M{X0} {zy(z * 1000):.1f}h-5" for z in range(0, 11, 2)) + '"/>')
rows = []
for p in (850, 700, 500, 300):
    layer = log(1000 / p)
    za, zb = (RD * t / GRAV * layer for t in (T_WARM, T_WARM - DROP))
    out.append(f'<path d="M{X0} {zy(za):.1f}L{X1} {zy(zb):.1f}" stroke="{BLUE}" stroke-width="2"/>')
    out.append(f'<path d="M{X0} {zy(za):.1f}H{X1}" stroke-dasharray="2 4" stroke-opacity="0.6"/>')
    rows.append((p, zb, (za + zb) / 2, RD / F * DROP / LENGTH * layer))
out.append("</g>")
for p, zb, zm, u in rows:
    r = 3 + 0.33 * u
    xm = (X0 + X1) / 2
    out.append(f'<circle cx="{xm}" cy="{zy(zm):.1f}" r="{r:.1f}" fill="#fff" stroke="{RED}" '
               f'stroke-width="2"/><circle cx="{xm}" cy="{zy(zm):.1f}" r="2" fill="{RED}"/>')
    out.append(text(X1 + 5, zy(zb) + 5, f"{p}", BLUE))
    out.append(text(xm + 18, zy(zm) - (22 if p == 300 else 12), f"{u:.0f} m/s", RED))
out.append(text(X1 + 5, zy(8300) - 24, "hPa", BLUE))
for z in range(0, 11, 2):
    out.append(text(X0 - 9, zy(z * 1000) + 5, str(z), INK, "end"))
out.append(f'<text transform="translate(358 185) rotate(-90)" text-anchor="middle">height (km)</text>')
out.append(text(X0, YB + 20, "south, warm") + text(X1, YB + 20, "north, cold", INK, "end"))
out.append(text((X0 + X1) / 2, YB + 40, "3000 km", INK, "middle"))
out.append(text((X0 + X1) / 2, 26, "circled dot: wind towards you", RED, "middle"))
out.append("</svg>")
assert abs(degrees(atan(0.5)) - 26.6) < 0.1
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
