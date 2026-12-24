"""The zeroth law of thermodynamics with body C used as a thermometer.

Left: thermometer C in contact with body A. Middle: the same thermometer in contact with
body B; its column stands at the same level (one value, LEVEL, sets both). Right: A and B put
in contact through a diathermal wall exchange no net heat, as the law states.
Used by content/thermodynamics/temperature-and-heat/zeroth-law.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/temperature-and-heat/zeroth-law-thermometer.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 240
TOP, BOTTOM = 120, 190          # pixel rows of the top and the bottom of the bodies
TUBE_TOP, TUBE_LEN = 30, 104    # thermometer tube: top row and length in pixels
LEVEL = 0.62                    # filled fraction of the tube: the common reading
A_W, B_W = 110, 90              # widths of the two bodies


def body(x, width, name):
    """Body A is a blue rectangle, body B a green one with round corners and a dashed edge."""
    if name == "A":
        shape = f'<rect x="{x}" y="{TOP}" width="{width}" height="{BOTTOM - TOP}" ' \
                f'fill="{BLUE}" fill-opacity="0.15" stroke="{BLUE}" stroke-width="2"/>'
    else:
        shape = f'<rect x="{x}" y="{TOP}" width="{width}" height="{BOTTOM - TOP}" rx="22" ' \
                f'fill="{GREEN}" fill-opacity="0.15" stroke="{GREEN}" stroke-width="2" ' \
                f'stroke-dasharray="7 3"/>'
    return shape + (f'<text x="{x + width // 2}" y="{BOTTOM - 14}" text-anchor="middle" '
                    f'font-size="15" font-weight="bold">{name}</text>')


def level_row():
    """Pixel row of the top of the thermometer column."""
    return round(TUBE_TOP + TUBE_LEN * (1 - LEVEL))


def thermometer(x):
    """Tube centred on column x, its lower end inside the body, filled up to LEVEL."""
    y = level_row()
    return (f'<rect x="{x - 5}" y="{y}" width="10" height="{TUBE_TOP + TUBE_LEN - y}" '
            f'fill="{OCHRE}"/>'
            f'<rect x="{x - 5}" y="{TUBE_TOP}" width="10" height="{TUBE_LEN}" rx="5" '
            f'fill="none" stroke="{INK}" stroke-width="2"/>'
            f'<text x="{x - 14}" y="{TUBE_TOP + 12}" text-anchor="end" font-size="15" '
            f'font-weight="bold">C</text>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']
XA, XB, XAB = 30, 230, 440          # left edges of A (left), B (middle) and of the pair (right)
ca, cb = XA + A_W // 2, XB + B_W // 2
out += [body(XA, A_W, "A"), thermometer(ca), body(XB, B_W, "B"), thermometer(cb)]
y = level_row()
out.append(f'<path d="M{ca + 9} {y}H{cb - 9}" fill="none" stroke="{INK}" stroke-dasharray="4 3"/>')
out.append(f'<text x="{(ca + cb) // 2}" y="{y - 7}" text-anchor="middle">same reading</text>')

# right: A and B in contact, no net heat flow across the common wall
out += [body(XAB, A_W, "A"), body(XAB + A_W, B_W, "B")]
xw, ym = XAB + A_W, TOP + 22
out.append(f'<path d="M{xw - 28} {ym}H{xw + 28}M{xw - 21} {ym - 4}L{xw - 28} {ym}l7 4'
           f'M{xw + 21} {ym - 4}L{xw + 28} {ym}l-7 4" fill="none" stroke="{RED}" '
           f'stroke-width="2"/>')
out.append(f'<path d="M{xw - 7} {ym - 9}l14 18m0 -18l-14 18" fill="none" stroke="{INK}" '
           f'stroke-width="2"/>')
out.append(f'<text x="{xw}" y="{TOP - 12}" text-anchor="middle">no net heat flow</text>')
# "therefore" arrow between the middle and the right panel
out.append(f'<path d="M352 150h50M352 158h50M398 144l12 10l-12 10" fill="none" stroke="{INK}" '
           f'stroke-width="2"/>')

out.append('<g text-anchor="middle">')
for x, text in ((ca, "A in equilibrium with C"), (cb, "B in equilibrium with C"),
                (xw, "A in equilibrium with B")):
    out.append(f'<text x="{x}" y="{BOTTOM + 26}">{text}</text>')
out.append("</g>")
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
