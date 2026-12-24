"""Sizes of the PMNS matrix elements and flavour content of the neutrino mass states.

Left: squares whose area is proportional to |U_ai|. Right: each mass state as a bar divided
according to |U_ai|^2, in the normal and in the inverted ordering (gaps not to scale).
Parameters: NuFIT 7.0 (arXiv:2612.27390, December 2026), fit "with ATM-IC23", best fit of each ordering.
Used by content/particle-physics/neutrinos/pmns-matrix.md.
Run: python figures/particle-physics/neutrinos/pmns-matrix-and-mass-states.py
"""

from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


def text(x, y, s, anchor="start", color=INK, size=12, box=0):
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


def save(out, w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
            f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" '
            f'fill="{INK}" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text(
        "\n".join([head, *out, "</svg>"]) + "\n", encoding="utf-8")


def pmns(S12, S13, S23, delta):
    """Mixing matrix from the sin^2 of the three angles and the CP phase in degrees."""
    s12, s13, s23 = sqrt(S12), sqrt(S13), sqrt(S23)
    c12, c13, c23 = sqrt(1 - S12), sqrt(1 - S13), sqrt(1 - S23)
    e = cos(delta * pi / 180) + 1j * sin(delta * pi / 180)
    return [[c12 * c13, s12 * c13, s13 / e],
            [-s12 * c23 - c12 * s23 * s13 * e, c12 * c23 - s12 * s23 * s13 * e, s23 * c13],
            [s12 * s23 - c12 * c23 * s13 * e, -c12 * s23 - s12 * c23 * s13 * e, c23 * c13]]


U = pmns(0.3039, 0.02240, 0.480, 207)      # normal ordering
U_IO = pmns(0.3034, 0.02245, 0.553, 287)   # inverted ordering
FLAV, COL = ("νₑ", "ν<tspan font-size='9' dy='3'>μ</tspan>", "ν<tspan font-size='9' dy='3'>τ</tspan>"), (RED, BLUE, GREEN)
out = []
for i in range(3):
    x = 80 + 78 * i
    out.append(text(x, 34, "ν" + "₁₂₃"[i], "middle"))
    out.append(text(34, 84 + 78 * i, FLAV[i], "middle", COL[i]))
    for a in range(3):
        y, v = 76 + 78 * a, abs(U[a][i])
        side = 58 * sqrt(v)
        out.append(f'<rect x="{x - side / 2:.1f}" y="{y - side / 2:.1f}" width="{side:.1f}" '
                   f'height="{side:.1f}" fill="{COL[a]}" fill-opacity="0.3" stroke="{COL[a]}"/>')
        out.append(text(x, y + (4 if v > 0.2 else 26), f"{v:.2f}", "middle"))


def bar(x, y, i, U):
    """Mass state i as a bar 116 px long, divided by flavour according to U."""
    left = x
    for a in range(3):
        w = 116 * abs(U[a][i]) ** 2
        out.append(f'<rect x="{left:.1f}" y="{y}" width="{w:.1f}" height="20" fill="{COL[a]}"/>')
        if w > 8:
            out.append(text(left + w / 2, y + 14, "eμτ"[a], "middle", "#fff", 12))
        left += w
    out.append(text(x - 6, y + 14, "ν" + "₁₂₃"[i], "end"))


out.append(line([(312, 280), (312, 40)], width=1))
out.append(line([(308, 46), (312, 38), (316, 46)], width=1))
out.append('<text transform="translate(304 160) rotate(-90)" text-anchor="middle">squared mass (not to scale)</text>')
out.append(text(400, 24, "normal ordering", "middle"))
out.append(text(576, 24, "inverted ordering", "middle"))
for i, y in ((2, 50), (1, 206), (0, 240)):
    bar(342, y, i, U)
for i, y in ((1, 50), (0, 84), (2, 240)):
    bar(518, y, i, U_IO)
for x, ya, yb in ((400, 74, 202), (576, 108, 236)):
    out.append(line([(x, ya), (x, yb)], INK, "3 3", 1))
    out.append(text(x, (ya + yb) / 2 + 4, "2.5 × 10⁻³ eV²", "middle", size=11, box=86))
out.append(text(400, 280, "ν₂ − ν₁: 7.45 × 10⁻⁵ eV²", "middle", size=11))
out.append(text(576, 280, "ν₂ − ν₁: 7.44 × 10⁻⁵ eV²", "middle", size=11))
save(out, 660, 300)
