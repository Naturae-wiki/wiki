"""Capillary rise: the balance at the meniscus and the heights reached.

Left: a meniscus with contact angle 40 degrees; its radius of curvature is R = r / cos(theta).
Right: heights h = 2 gamma cos(theta) / (rho g r) computed for water (theta = 0) in glass tubes of
radius 1.0, 0.5 and 0.25 mm and for mercury (theta = 140 degrees) in a tube of radius 0.5 mm.
Heights are to scale; widths are enlarged 5 times with respect to them.
Used by content/fluid-dynamics/fluid-statics/capillarity.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/fluid-dynamics/fluid-statics/capillary-rise-and-meniscus.py
"""
from math import *
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py


def text(x, y, s, color=INK, anchor="middle", size=13):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


def line(pts, color=INK, w=1.5, dash=""):
    """Open polyline through pixel points."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{w}"{d}/>'


def area(pts, color, opacity=0.2, stroke="none"):
    """Filled polygon."""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{p}" fill="{color}" fill-opacity="{opacity}" stroke="{stroke}" stroke-width="1.5"/>'


def arrow(x0, y0, x1, y1, color=INK, w=2, dash=""):
    """Arrow from (x0, y0) to (x1, y1) with a filled head at the end."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 8 * ux, y1 - 8 * uy
    head = [(x1, y1), (bx - 3.5 * uy, by + 3.5 * ux), (bx + 3.5 * uy, by - 3.5 * ux)]
    return line([(x0, y0), (bx, by)], color, w, dash) + area(head, color, 1)


def write(parts):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}" stroke-linejoin="round">\n')
    Path(__file__).with_suffix(".svg").write_text(svg + "\n".join(parts) + "\n</svg>\n", encoding="utf-8")


W, H = 660, 350
G = 9.81
out = [text(125, 20, "At the meniscus"), text(455, 20, "Rise and fall in glass tubes")]

# --- Left: enlarged meniscus ---
CX, RP, YB = 125, 62, 145               # axis, tube radius (pixels), height of the contact line
TH = radians(40)
RC = RP / cos(TH)                       # radius of curvature
yc = YB - RC * sin(TH)                  # centre of the arc, above the liquid
arc = []
for i in range(25):
    a = (pi / 2 - TH) * (2 * i / 24 - 1)
    arc.append((CX + RC * sin(a), yc + RC * cos(a)))
out.append(area(arc + [(CX + RP, 270), (CX - RP, 270)], BLUE, 0.2))
out.append(line(arc, BLUE, 2.4))
for s in (-1, 1):
    out.append(area([(CX + s * RP, 45), (CX + s * (RP + 9), 45), (CX + s * (RP + 9), 270), (CX + s * RP, 270)], INK, 0.25))
    # pull of the surface on the liquid column's rim, seen from the wall: along the surface
    x, y = CX + s * RP, YB
    # the reaction of the wall on the liquid points up along the tangent
    out.append(arrow(x, y, x + s * 62 * sin(TH), y - 62 * cos(TH), RED, 2.6))
out.append(line([(CX, yc), (CX + RP, YB)], INK, 1.2, "4 3") + text(CX + 40, yc + 18, "R"))
out.append(f'<circle cx="{CX}" cy="{yc:.1f}" r="2.5" fill="{INK}"/>')
out.append(line([(CX, 250), (CX + RP, 250)], INK, 1.2) + text(CX + RP / 2, 244, "r"))
# contact angle, inside the liquid, between the wall (down) and the surface
x, y = CX - RP, YB
pts = [(x + 34 * sin(TH * i / 8), y + 34 * cos(TH * i / 8)) for i in range(9)]
out.append(line(pts, GREEN, 2) + text(x + 17, y + 52, "θ", GREEN))
out.append(text(CX, 66, "air, pressure p₀"))
out.append(text(CX, 212, "p₀ − 2γ/R", BLUE))
out.append(text(125, 296, "red: pull of the wall along", RED) + text(125, 314, "the surface, γ per unit length", RED))

# --- Right: tubes ---
YL, SV, SHZ = 250, 3.3, 16.5            # level outside, pixels per mm (vertical, horizontal)


def tube(cx, r, gamma, rho, theta, color):
    """Tube of radius r (mm) with the liquid at its equilibrium height."""
    h = 2 * gamma * cos(theta) / (rho * G * r * 1e-3) * 1e3
    w = r * SHZ
    rc = r / cos(theta)                 # signed radius of curvature, mm
    men = []
    for i in range(13):
        x = r * (i / 6 - 1)
        men.append((cx + x * SHZ, YL - SV * (h + rc - (1 if rc > 0 else -1) * sqrt(max(rc * rc - x * x, 0)))))
    top = 40
    s = [f'<rect x="{cx - w:.1f}" y="{top}" width="{2 * w:.1f}" height="250" fill="#fbf8f2"/>']
    s.append(area(men + [(cx + w, 290), (cx - w, 290)], color, 0.35) + line(men, color, 2))
    s.append(line([(cx - w, top), (cx - w, 290)], INK, 2) + line([(cx + w, top), (cx + w, 290)], INK, 2))
    return h, s


def dish(x0, x1, color):
    return [area([(x0, YL), (x1, YL), (x1, 305), (x0, 305)], color, 0.35),
            line([(x0, YL - 14), (x0, 305), (x1, 305), (x1, YL - 14)], INK, 2)]


out += dish(286, 522, BLUE) + dish(550, 646, OCHRE)
for cx, r in ((316, 1.0), (404, 0.5), (478, 0.25)):
    h, s = tube(cx, r, 0.0728, 998, 0.0, BLUE)
    out += s
    out.append(text(cx + r * SHZ + 5, YL - SV * h + 5, f"{h:.0f} mm", BLUE, "start"))
    out.append(text(cx, 324, f"{r:g}"))
h, s = tube(572, 0.5, 0.4865, 13546, radians(140), OCHRE)
out += s
out.append(text(586, YL - SV * h + 5, f"{h:.0f} mm".replace("-", "−"), INK, "start") + text(572, 324, "0.5"))
out.append(text(404, 343, "water: tube radius (mm)") + text(598, 343, "mercury"))
write(out)
