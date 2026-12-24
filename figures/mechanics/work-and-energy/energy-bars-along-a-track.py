"""Kinetic and potential energy of a 500 kg car on a frictionless track with a loop.

Top: the track to scale (start 20 m up, loop of radius 7 m, final hill 12 m). Bottom: the split
of the constant total energy at four points.
Used by content/mechanics/work-and-energy/conservation-of-mechanical-energy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/work-and-energy/energy-bars-along-a-track.py
"""
from math import cos, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 380


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(d, color=INK, width=1.0, extra=""):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


def arrow(x0, y0, x1, y1, color=INK, width=2.0, extra="", size=8):
    """Straight arrow from (x0, y0) to (x1, y1), with a filled head."""
    length = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / length, (y1 - y0) / length
    bx, by = x1 - size * ux, y1 - size * uy
    half = 0.45 * size
    head = (f"{x1:.1f},{y1:.1f} {bx - half * uy:.1f},{by + half * ux:.1f} "
            f"{bx + half * uy:.1f},{by - half * ux:.1f}")
    return (line(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width, extra)
            + f'<polygon points="{head}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
M, G, START, R, HILL = 500.0, 9.81, 20.0, 7.0, 12.0
PX = 7.2                                    # pixels per metre
GROUND = 178
E = M * G * START / 1000                    # total energy, kJ
XA, XB, XC, XD = 80, 235, 370, 545
POINTS = [("A", XA, START), ("B", XB, 0.0), ("C", XC, 2 * R), ("D", XD, HILL)]


def py(h):
    return GROUND - PX * h


def smooth(xa, ha, xb, hb, n=20):
    """Cosine ramp between two heights."""
    pts = []
    for i in range(n + 1):
        s = i / n
        h = ha + (hb - ha) * (1 - cos(pi * s)) / 2
        pts.append(f"{xa + (xb - xa) * s:.1f},{py(h):.1f}")
    return pts


# --- Track ---
track = smooth(XA, START, XB - 15, 0) + [f"{XC},{py(0):.1f}"] + smooth(XC + 45, 0, XD, HILL)
track += smooth(XD, HILL, XD + 95, 6)
out.append(f'<polyline points="{" ".join(track)}" fill="none" stroke="{INK}" stroke-width="2.5"/>')
out.append(f'<circle cx="{XC}" cy="{py(R):.1f}" r="{R * PX:.1f}" fill="none" stroke="{INK}" stroke-width="2.5"/>')
out.append(line(f"M30 {py(START):.1f}H650", INK, 0.8, ' stroke-dasharray="2 4"'))
out.append(text(648, py(START) - 6, "starting height, 20 m", INK, "end"))
for name, x, h in POINTS:
    v = sqrt(2 * G * (START - h))
    y = py(h)
    out.append(f'<circle cx="{x}" cy="{y:.1f}" r="5.5" fill="{OCHRE}" stroke="{INK}"/>')
    label = f"{it(name)}: {h:.0f} m, " + ("at rest" if v == 0 else f"{v:.1f} m/s")
    below = name == "B"
    out.append(text(x, y + 20 if below else y - 11, label))

# --- Bars: potential at the bottom, kinetic on top ---
Y0, SCALE = 345, 1.15                       # row of zero energy, pixels per kJ
out.append(line(f"M30 {Y0}H650"))
out.append(line(f"M30 {Y0 - E * SCALE:.1f}H650", INK, 1, ' stroke-dasharray="6 3"'))
out.append(text(648, Y0 - E * SCALE - 6, f"total {it('E')} = {E:.1f} kJ", INK, "end"))
for name, x, h in POINTS:
    u = M * G * h / 1000
    k = E - u
    if u:
        out.append(f'<rect x="{x - 24}" y="{Y0 - u * SCALE:.1f}" width="48" height="{u * SCALE:.1f}" '
                   f'fill="{BLUE}" fill-opacity="0.3" stroke="{BLUE}"/>')
        out.append(text(x + 30, Y0 - u * SCALE / 2 + 4, f"{it('U')} = {u:.1f}", BLUE, "start"))
    if k:
        out.append(f'<rect x="{x - 24}" y="{Y0 - E * SCALE:.1f}" width="48" height="{k * SCALE:.1f}" '
                   f'fill="{RED}" fill-opacity="0.65" stroke="{RED}"/>')
        out.append(text(x + 30, Y0 - (u + k / 2) * SCALE + 4, f"{it('K')} = {k:.1f}", RED, "start"))
    out.append(text(x, Y0 + 17, it(name)))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
