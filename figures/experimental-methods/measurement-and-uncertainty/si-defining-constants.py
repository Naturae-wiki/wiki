"""The 2019 SI: seven defining constants with exact values fix the seven base units.

Left: the defining constants and their exact values. Right: the base units. A thick solid line joins
each unit to the constant that chiefly defines it; thin dashed lines show the other constants it
also depends on, through the second, metre and kilogram that appear in that constant's unit.
Used by content/experimental-methods/measurement-and-uncertainty/si-units.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/experimental-methods/measurement-and-uncertainty/si-defining-constants.py
"""
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 350
SUB = '<tspan baseline-shift="sub" font-size="9">{}</tspan>'
# (constant as SVG text, exact value, base unit symbol, base unit name)
ROWS = [
    ("Δν" + SUB.format("Cs"), "9 192 631 770 Hz", "s", "second"),
    ("c", "299 792 458 m/s", "m", "metre"),
    ("h", "6.626 070 15 × 10⁻³⁴ J s", "kg", "kilogram"),
    ("e", "1.602 176 634 × 10⁻¹⁹ C", "A", "ampere"),
    ("k", "1.380 649 × 10⁻²³ J/K", "K", "kelvin"),
    ("N" + SUB.format("A"), "6.022 140 76 × 10²³ /mol", "mol", "mole"),
    ("K" + SUB.format("cd"), "683 lm/W", "cd", "candela"),
]
# Other constants (row indices) each unit depends on.
ALSO = {1: [0], 2: [0, 1], 3: [0], 4: [0, 2], 6: [0, 2]}  # c cancels in the joule and the watt
CX0, CX1 = 10, 290      # constant boxes, left and right edges
UX0, UX1 = 470, 650     # unit boxes
TOP, STEP, BOX = 52, 41, 30


def row_y(i):
    """Vertical centre of row i."""
    return TOP + i * STEP + BOX / 2


def main():
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
           f'<text x="{(CX0 + CX1) / 2}" y="30" text-anchor="middle" font-size="13">defining constant (exact)</text>',
           f'<text x="{(UX0 + UX1) / 2}" y="30" text-anchor="middle" font-size="13">base unit</text>']
    # Secondary dependencies first, so the boxes are drawn on top of them.
    lines = []
    for unit, consts in ALSO.items():
        for c in consts:
            lines.append(f"M{CX1} {row_y(c):.1f}L{UX0} {row_y(unit):.1f}")
    svg.append(f'<path d="{"".join(lines)}" fill="none" stroke="{INK}" stroke-opacity="0.55" '
               f'stroke-width="0.9" stroke-dasharray="4 3"/>')
    main_links = "".join(f"M{CX1} {row_y(i):.1f}H{UX0}" for i in range(len(ROWS)))
    svg.append(f'<path d="{main_links}" fill="none" stroke="{INK}" stroke-width="2.2"/>')
    for i, (const, value, sym, name) in enumerate(ROWS):
        y = TOP + i * STEP
        svg.append(f'<rect x="{CX0}" y="{y}" width="{CX1 - CX0}" height="{BOX}" rx="4" fill="#ffffff" '
                   f'stroke="{BLUE}" stroke-width="1.4"/>')
        svg.append(f'<text x="{CX0 + 10}" y="{y + 20}" font-style="italic" font-size="13">{const}</text>')
        svg.append(f'<text x="{CX0 + 62}" y="{y + 20}">{value}</text>')
        svg.append(f'<rect x="{UX0}" y="{y}" width="{UX1 - UX0}" height="{BOX}" rx="4" fill="#ffffff" '
                   f'stroke="{RED}" stroke-width="1.4"/>')
        svg.append(f'<text x="{UX0 + 12}" y="{y + 20}" font-weight="bold" font-size="13">{sym}</text>')
        svg.append(f'<text x="{UX0 + 60}" y="{y + 20}">{name}</text>')
    svg.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(svg) + "\n")


if __name__ == "__main__":
    main()
