"""A three-jet event drawn from a simple hadronization model, and how jets narrow with energy.

Model: a parton of energy E becomes hadrons spread evenly in rapidity (N = 3 per unit), each with
momentum KT = 0.35 GeV across the axis and the pion mass. Left: the hadron momenta of three jets
of 12.7, 11.0 and 6.3 GeV at 90, 120 and 150 degrees. Right: half-opening angle, the ratio of
summed transverse to summed longitudinal momentum, against E. Gluon radiation is left out.
Used by content/particle-physics/electromagnetic-and-strong-interactions/jets.md.
Run: python figures/particle-physics/electromagnetic-and-strong-interactions/three-jets-and-collimation.py
"""

from math import asinh, atan, cos, cosh, degrees, hypot, log10, radians, sin, sinh
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


def text(x, y, s, anchor="middle", color=INK, size=12, box=0):
    """Text at (x, y); box > 0 puts a white rectangle of that width behind it."""
    left = {"start": x, "middle": x - box / 2, "end": x - box}[anchor]
    rect = f'<rect x="{left - 2:.1f}" y="{y - 11:.1f}" width="{box + 4}" height="15" fill="#fff"/>'
    return (rect if box else "") + (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" '
                                    f'fill="{color}" font-size="{size}">{s}</text>')


def line(pts, color=INK, dash="", width=2):
    """Polyline through pixel points."""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def vtext(x, y, s):
    """Vertical axis title."""
    return f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>'


def save(out, w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
            f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" '
            f'fill="{INK}" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text(
        "\n".join([head, *out, "</svg>"]) + "\n", encoding="utf-8")


KT, N = 0.35, 3
MT = hypot(KT, 0.13957)     # transverse mass of a pion, GeV


def reach(e):
    """Largest hadron rapidity in a jet of energy e (GeV)."""
    return asinh(e / (N * MT))


def half_angle(e):
    y = reach(e)
    return degrees(atan(KT * y / (MT * (cosh(y) - 1))))


# --- Left: momenta of the hadrons ---
ANGLES = (150, 120, 90)      # angle between the other two jets
total = sum(sin(radians(a)) for a in ANGLES)
energies = [30 * sin(radians(a)) / total for a in ANGLES]
axes = [90, 90 + 90, 90 - 120]   # jets 1, 2, 3: 1-2 = 90, 1-3 = 120, 2-3 = 150
out = [text(150, 16, "hadron momenta, 30 GeV in total")]
CX, CY, SC = 150, 150, 30
COL = [(GREEN, "2 3", "6.3 GeV"), (BLUE, "6 3", "11.0 GeV"), (RED, "", "12.7 GeV")]
for k, (e, ax) in enumerate(zip(energies, axes)):
    color, dash, label = COL[k]
    count = round(N * reach(e))
    c, s = cos(radians(ax)), sin(radians(ax))
    for i in range(count):
        y = (i + 0.5) * reach(e) / count
        pl, pt = MT * sinh(y), KT * (-1) ** i * (0.6 + 0.8 * ((i * 7) % 5) / 4)
        tip = (CX + SC * (pl * c - pt * s), CY - SC * (pl * s + pt * c))
        out.append(line([(CX, CY), tip], color, dash, 1.6))
    far = MT * sinh(reach(e)) * 0.95 + 0.6
    dx, dy = {0: (38, 8), 1: (24, -26), 2: (-58, 16)}[k]
    out.append(text(CX + SC * far * c + dx, CY - SC * far * s + dy, label, color=color))
out.append(line([(20, 285), (20 + 2 * SC, 285)], INK, "", 1.5))
out.append(text(20 + 2 * SC + 6, 289, "2 GeV", "start"))

# --- Right: opening angle against energy ---
X0, X1, Y0, Y1 = 385, 635, 250, 28


def px(e):
    return X0 + log10(e / 2) / log10(1000 / 2) * (X1 - X0)


def py(a):
    return Y0 - log10(a / 0.3) / log10(100 / 0.3) * (Y0 - Y1)


out.append(line([(X0, Y1), (X0, Y0), (X1, Y0)], INK, "", 1))
for e in (2, 10, 100, 1000):
    out += [line([(px(e), Y0), (px(e), Y0 + 4)], INK, "", 1), text(px(e), Y0 + 17, e)]
for a in (1, 10, 100):
    out += [line([(X0 - 4, py(a)), (X0, py(a))], INK, "", 1), text(X0 - 7, py(a) + 4, f"{a}°", "end")]
out.append(text((X0 + X1) / 2, Y0 + 36, "jet energy (GeV)"))
out.append(vtext(343, (Y0 + Y1) / 2, "half-opening angle"))
grid = [2 * 500 ** (i / 40) for i in range(41)]
out.append(line([(px(e), py(half_angle(e))) for e in grid]))
for e, color, label in ((3.7, GREEN, "SPEAR 1975: 36°"), (13.7, BLUE, "PETRA 1979: 15°"),
                        (500, RED, "LHC: 0.8°")):
    x, y = px(e), py(half_angle(e))
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{color}"/>')
    out.append(text(x + 9, y - 6, label, "start", color) if e < 100
               else text(x - 9, y + 14, label, "end", color))
save(out, 660, 300)
