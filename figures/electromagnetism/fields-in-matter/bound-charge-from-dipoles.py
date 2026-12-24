"""Bound charge from rows of dipoles: uniform and increasing polarization.

A bar is cut into cells, each a dipole with charge -P at its left end and +P at its right end
(per unit area of the bar). Where two cells touch, the net charge is the difference of the two.
Top: the dipoles, drawn as arrows with length proportional to P. Bottom: the net charge at each
junction and at the two ends, computed by adding the ends that meet there.
Used by content/electromagnetism/fields-in-matter/polarization.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/fields-in-matter/bound-charge-from-dipoles.py
"""
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 700, 335
CELL, TOP, BAR = 46, 60, 64         # cell width, top and height of the bar
YC, UNIT = 215, 11                  # zero line of the charge plot, pixels per unit of charge
CASES = [(45, "uniform P", [6] * 6), (380, "P growing to the right", [1, 2, 3, 4, 5, 6])]


def charges(p):
    """Net charge at the left end, at each junction and at the right end."""
    left, right = [-q for q in p] + [0], [0] + p
    return [a + b for a, b in zip(left, right)]


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}" '
       'text-anchor="middle">']
for x0, title, p in CASES:
    q = charges(p)
    assert sum(q) == 0
    x1 = x0 + CELL * len(p)
    out.append(f'<text x="{(x0 + x1) / 2}" y="28" font-size="14">{title}</text>')
    out.append(f'<rect x="{x0}" y="{TOP}" width="{x1 - x0}" height="{BAR}" fill="{INK}" '
               f'fill-opacity=".05" stroke="{INK}"/>')
    lines = "".join(f"M{x0 + CELL * i} {TOP}v{BAR}" for i in range(1, len(p)))
    out.append(f'<path d="{lines}" stroke="{INK}" stroke-dasharray="3 4" stroke-opacity=".6"/>')
    for i, m in enumerate(p):
        c, y, half = x0 + CELL * (i + 0.5), TOP + BAR / 2, 3 * m
        h = min(8, 2 * half)
        out.append(f'<path d="M{c - half} {y}H{c + half - 5}" stroke="{INK}" stroke-width="2.5"/>')
        out.append(f'<polygon points="{c + half},{y} {c + half - h},{y - 5} {c + half - h},{y + 5}"/>')
    out.append(f'<path d="M{x0 - 14} {YC}H{x1 + 14}" stroke="{INK}"/>')
    for i, v in enumerate(q):
        x = x0 + CELL * i
        if v == 0:
            out.append(f'<text x="{x}" y="{YC - 7}">0</text>')
            continue
        y = YC - max(v, 0) * UNIT
        color = RED if v > 0 else BLUE
        out.append(f'<rect x="{x - 7}" y="{y}" width="14" height="{abs(v) * UNIT}" fill="{color}"/>')
        ty = y - 6 if v > 0 else YC + abs(v) * UNIT + 16
        out.append(f'<text x="{x}" y="{ty}">{"+" if v > 0 else "−"}{abs(v)}</text>')
out.append(f'<text x="350" y="{H - 12}">net charge where cells meet and at the two ends '
           '(arbitrary units); each row adds up to zero</text>')
out.append("</svg>")

if __name__ == "__main__":
    for _, title, p in CASES:
        print(title, charges(p))
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
