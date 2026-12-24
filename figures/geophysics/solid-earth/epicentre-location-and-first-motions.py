"""Locating an earthquake from S-minus-P times, and the P first motions of a strike-slip fault.

Left: map with three stations; each circle has the radius given by the S-minus-P time times
8.196 km/s (vP = 6 km/s, vP/vS = sqrt(3)). Since the source is 10 km deep the circles overlap
slightly instead of meeting in a point. Right: amplitude of the P wave radiated in the horizontal
plane by a vertical strike-slip fault, |sin 2 phi|, with the sense of the first motion.
Used by content/geophysics/solid-earth/earthquake-seismology.md.
"""

from math import *
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def text(x, y, s, anchor="middle", color=INK, size=13, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}"{extra}>{s}</text>')


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def curve(points, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def arrow(x1, y1, x2, y2, color=INK, width=1.5, head=8):
    a = atan2(y2 - y1, x2 - x1)
    path(f"M{x1:.1f} {y1:.1f}L{x2 - head * 0.7 * cos(a):.1f} {y2 - head * 0.7 * sin(a):.1f}", color, width)
    p = [(x2 - head * cos(a + s), y2 - head * sin(a + s)) for s in (0.4, -0.4)]
    out.append(f'<polygon points="{x2:.1f},{y2:.1f} {p[0][0]:.1f},{p[0][1]:.1f} '
               f'{p[1][0]:.1f},{p[1][1]:.1f}" fill="{color}"/>')


def save(w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">\n')
    Path(__file__).with_suffix(".svg").write_text(svg + "\n".join(out) + "\n</svg>\n", encoding="utf-8")


K = 6.0 / (sqrt(3) - 1)                        # km/s
STATIONS = [("A", 0, 0, 6.22), ("B", 100, 0, 9.91), ("C", 60, 110, 9.37)]
S = 270 / 150                                  # pixels per km
STYLE = [(BLUE, ""), (RED, "7 4"), (GREEN, "2 4")]


def X(x):
    return 50 + (x + 25) * S


def Y(y):
    return 310 - (y + 25) * S


out.append('<clipPath id="map"><rect x="50" y="40" width="270" height="270"/></clipPath>')
path("M50 40H320V310H50Z")
out.append('<g clip-path="url(#map)">')
for (name, x, y, dt), (color, dash) in zip(STATIONS, STYLE):
    out.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{dt * K * S:.1f}" fill="none" '
               f'stroke="{color}" stroke-width="2"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
out.append("</g>")
for (name, x, y, dt), (color, dash) in zip(STATIONS, STYLE):
    px, py = X(x), Y(y)
    out.append(f'<polygon points="{px:.1f},{py - 8:.1f} {px - 7:.1f},{py + 5:.1f} {px + 7:.1f},{py + 5:.1f}" fill="{color}"/>')
    text(px, py + 21 if y == 0 else py - 14, f"{name}: {dt:.2f} s", color=color)
ex, ey = X(30), Y(40)
path(f"M{ex - 6:.1f} {ey - 6:.1f}l12 12M{ex + 6:.1f} {ey - 6:.1f}l-12 12", INK, 2.5)
text(ex - 14, ey + 5, "epicentre", "end")
for v in (0, 50, 100):
    path(f"M{X(v):.1f} 310v5M50 {Y(v):.1f}h-5")
    text(X(v), 329, str(v))
    text(41, Y(v) + 4, str(v), "end")
text(185, 348, "east (km)")
vtext(13, 175, "north (km)")
text(185, 24, "distances from S-minus-P times")

# --- radiation pattern: fault along the vertical, left side moves up ---
CX, CY, R = 500, 175, 105
for q in range(4):
    pts = []
    for i in range(19):
        a = radians(90 * q + 5 * i)
        r = R * abs(sin(2 * a))
        pts.append(f"{CX + r * cos(a):.1f} {CY - r * sin(a):.1f}")
    push = q in (1, 3)
    path("M" + "L".join(pts) + "Z", RED if push else BLUE, 1.6, "" if push else "6 4")
    out[-1] = out[-1].replace('fill="none"', f'fill="{RED if push else BLUE}" fill-opacity="0.15"')
    c, s = cos(radians(90 * q + 45)), -sin(radians(90 * q + 45))
    a, b = (R + 6, R + 34) if push else (R + 34, R + 6)
    arrow(CX + a * c, CY + a * s, CX + b * c, CY + b * s, RED if push else BLUE, 2.2, 10)
    text(CX + 0.62 * R * c, CY + 0.62 * R * s + 5, "push" if push else "pull", color=RED if push else BLUE)
path(f"M{CX} 48V302", INK, 2.6)
path(f"M{CX - 128} {CY}H{CX + 128}", INK, 1, "2 4")
arrow(CX - 11, CY + 32, CX - 11, CY - 32, INK, 2.4, 11)
arrow(CX + 11, CY - 32, CX + 11, CY + 32, INK, 2.4, 11)
text(CX, 24, "first P motion around a fault")
text(CX, 322, "fault")
text(CX + 160, CY - 6, "auxiliary", "end")
text(CX + 160, CY + 17, "plane", "end")
save(670, 358)
