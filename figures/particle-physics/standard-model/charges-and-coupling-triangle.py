"""Charges of one generation and of the Higgs doublet, and the electroweak coupling triangle.

Left: every field at its weak isospin T3 and hypercharge Y (convention Q = T3 + Y); lines of equal
electric charge are diagonals. Right: a right triangle with legs g and g'; its height on the
hypotenuse is e and the angle beside g is the weak mixing angle.
Used by content/particle-physics/standard-model/standard-model-gauge-group.md.
Run: python figures/particle-physics/standard-model/charges-and-coupling-triangle.py
"""

from math import asin, cos, hypot, sin, sqrt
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


def px(t):
    return 190 + t * 190


def py(y):
    return 140 - y * 105


out = [line([(48, 22), (48, 262), (332, 262)], INK, "", 1)]
for t, s in ((-0.5, "−½"), (0, "0"), (0.5, "½")):
    out += [line([(px(t), 262), (px(t), 266)], INK, "", 1), text(px(t), 280, s)]
for y, s in ((-1, "−1"), (-0.5, "−½"), (0, "0"), (0.5, "½"), (1, "1")):
    out += [line([(44, py(y)), (48, py(y))], INK, "", 1), text(40, py(y) + 4, s, "end")]
out += [text(190, 297, "weak isospin T₃"), vtext(14, 142, "hypercharge Y")]
for q, s in ((-1, "−1"), (-1 / 3, "−⅓"), (0, "0"), (2 / 3, "⅔"), (1, "1")):
    ends = [(t, q - t) for t in (-0.72, 0.68)]
    ends = [(max(t, q - 1.1), min(q - t, 1.1)) if q - t > 1.1 else (t, q - t) for t, _ in ends]
    ends = [(q + 1.12, -1.12) if y < -1.12 else (t, y) for t, y in ends]
    out.append(line([(px(t), py(y)) for t, y in ends], INK, "2 4", 1))
    t, y = ends[1]
    out.append(text(px(t) + 4, py(y) + (4 if q > -1 else 0), f"Q = {s}", "start", size=11))
FIELDS = [(0.5, 1 / 6, "u", "L", 1), (-0.5, 1 / 6, "d", "L", 1), (0, 2 / 3, "u", "R", 1),
          (0, -1 / 3, "d", "R", 1), (0.5, -0.5, "ν", "L", 0), (-0.5, -0.5, "e", "L", 0),
          (0, -1, "e", "R", 0), (0.5, 0.5, "ϕ", "+", 2), (-0.5, 0.5, "ϕ", "0", 2)]
for y, color in ((1 / 6, RED), (-0.5, BLUE), (0.5, GREEN)):
    out.append(line([(px(-0.5), py(y)), (px(0.5), py(y))], color, "", 1.2))
for t, y, name, tag, kind in FIELDS:
    x, v = px(t), py(y)
    if kind == 1:
        out.append(f'<rect x="{x - 5:.1f}" y="{v - 5:.1f}" width="10" height="10" fill="{RED}"/>')
    elif kind == 0:
        out.append(f'<circle cx="{x:.1f}" cy="{v:.1f}" r="5.5" fill="{BLUE}"/>')
    else:
        out.append(f'<polygon points="{x:.1f},{v - 6:.1f} {x - 6:.1f},{v + 5:.1f} '
                   f'{x + 6:.1f},{v + 5:.1f}" fill="{GREEN}"/>')
    color = (BLUE, RED, GREEN)[kind]
    label = f'{name}<tspan font-size="9" dy="{-4 if kind == 2 else 3}">{tag}</tspan>'
    out.append(text(x - 27, v - 8, label, "start", color, 13, 14))

# --- Right: triangle, 1 unit of coupling = SC pixels ---
S2, E = 0.2315, 0.314
G, GP = E / sqrt(S2), E / sqrt(1 - S2)
GZ, SC = hypot(G, GP), 270
AX, AY = 400, 190
top = (AX + SC * G * G / GZ, AY - SC * E)
right = (AX + SC * GZ, AY)
out += [line([(AX, AY), top], BLUE, "", 2.5), line([top, right], GREEN, "8 4", 2.5),
        line([(AX, AY), right], INK, "", 2.5), line([top, (top[0], AY)], RED, "3 3", 2.5)]
out.append(text((AX + top[0]) / 2 - 8, (AY + top[1]) / 2 - 8, f"g = {G:.3f}", "end", BLUE))
out.append(text((right[0] + top[0]) / 2 + 2, (AY + top[1]) / 2 - 24, f"g′ = {GP:.3f}",
                "start", GREEN))
out.append(text(top[0] - 6, AY - 30, f"e = {E:.3f}", "end", RED))
out.append(text((AX + right[0]) / 2, AY + 20, f"√(g² + g′²) = {GZ:.3f}"))
th = asin(sqrt(S2))
arc = [(AX + 42 * cos(a * th / 8), AY - 42 * sin(a * th / 8)) for a in range(9)]
out += [line(arc, INK, "", 1), text(AX + 47, AY - 8, 'θ<tspan font-size="9" dy="3">W</tspan>', "start")]
out += [f'<rect x="384" y="246" width="10" height="10" fill="{RED}"/>',
        text(399, 255, "quarks (three colors)", "start"),
        f'<circle cx="389" cy="271" r="5.5" fill="{BLUE}"/>', text(399, 275, "leptons", "start"),
        f'<polygon points="389,284 383,295 395,295" fill="{GREEN}"/>',
        text(399, 295, "Higgs doublet", "start")]
save(out, 660, 304)
