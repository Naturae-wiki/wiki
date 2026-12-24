"""Equipotentials of the Earth at equal steps of potential, above the graph of the potential.
Used by content/mechanics/gravitation-and-central-forces/gravitational-potential.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/gravitation-and-central-forces/equipotentials-point-mass.py
"""
from math import cos, hypot, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 470


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(pts, color=INK, width=2, dash="", fill="none", close=False):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else "")
    style = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>'


def arrow(x0, y0, x1, y1, color=INK, width=2, dash=""):
    """Straight arrow with a filled head at (x1, y1)."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    tip = [(x1, y1), (bx - 4 * uy, by + 4 * ux), (bx + 4 * uy, by - 4 * ux)]
    return line([(x0, y0), (bx, by)], color, width, dash) + line(tip, color, 1, "", color, True)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

GM, R = 398.6, 6.371        # units: 10^12 m^3/s^2 and 10^6 m, so GM / r is in MJ/kg
CX, CY = 70, 128            # centre of the Earth in the upper drawing
S = 13.2                    # pixels per 10^6 m, shared by both drawings
LEVELS = (-60, -50, -40, -30, -20, -10)


def py(phi):
    """Potential in MJ/kg -> pixel row."""
    return 256 - phi / 65 * 170


out.append(f'<clipPath id="top"><rect x="0" y="0" width="{W}" height="238"/></clipPath>')
out.append('<g clip-path="url(#top)">')
for phi in LEVELS:
    r = GM / -phi * S
    out.append(f'<circle cx="{CX}" cy="{CY}" r="{r:.1f}" fill="none" stroke="{BLUE}" stroke-width="1.6"/>')
out.append("</g>")
out.append(f'<circle cx="{CX}" cy="{CY}" r="{R * S:.1f}" fill="{OCHRE}" fill-opacity="0.35" stroke="{INK}"/>')
out.append(text(CX, CY + 4, "Earth", anchor="middle"))
for r0, deg in ((17.5, 16), (17.5, -16), (30, 9), (30, -9)):
    size = 0.9 * 1000 * GM / r0**2 / 26      # arrow length proportional to g
    a = deg * pi / 180
    x, y = CX + r0 * S * cos(a), CY - r0 * S * sin(a)
    out.append(arrow(x, y, x - size * cos(a), y + size * sin(a), RED, 2))
out.append(text(CX + 17.5 * S + 4, CY - 17.5 * S * sin(16 * pi / 180) - 6, it("g"), RED))
out.append(text(CX + 30 * S + 4, CY - 30 * S * sin(9 * pi / 180) - 6, it("g"), RED))

# --- Graph of the potential on the same radial scale ---
xs = [R * (42 / R) ** (i / 50) for i in range(51)]
for phi in LEVELS:
    x = CX + GM / -phi * S
    out.append(line([(x, CY), (x, py(phi)), (CX, py(phi))], INK, 0.7, "2 4"))
    out.append(text(CX - 8, py(phi) + 4, f"−{-phi}", anchor="end"))
out.append(line([(CX, py(0)), (CX + 42.5 * S, py(0))], width=1))
out.append(line([(CX, py(0)), (CX, py(-66))], width=1))
out.append(text(CX - 8, py(0) + 4, "0", anchor="end"))
out.append(line([(CX + r * S, py(-GM / r)) for r in xs], BLUE, 2.4))
for r in (10, 20, 30, 40):
    out.append(line([(CX + r * S, py(-66)), (CX + r * S, py(-66) + 5)], width=1))
    out.append(text(CX + r * S, py(-66) + 18, r, anchor="middle"))
out.append(line([(CX, py(-66)), (CX + 42.5 * S, py(-66))], width=1))
out.append(text(CX + 21 * S, py(-66) + 36, f"distance from the centre, {it('r')} (1000 km)", anchor="middle"))
out.append(text(CX + 15.5 * S, py(-33), f"{it('ϕ')} = −{it('GM')}/{it('r')}", BLUE))
out.append(f'<text transform="translate(18 {py(-33):.0f}) rotate(-90)" text-anchor="middle" fill="{INK}">potential (MJ/kg)</text>')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
