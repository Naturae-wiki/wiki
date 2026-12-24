"""How many digits does the product 4.7 cm x 12.35 cm deserve?

Top bar: the range of the true area if each side is known to half a unit of its last digit
(4.65 to 4.75 cm and 12.345 to 12.355 cm). Below: the range implied by writing the result with
five, three, two or one significant figures, again half a unit of the last digit either way.
Two figures match the real range best.
Used by content/experimental-methods/measurement-and-uncertainty/significant-figures.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/experimental-methods/measurement-and-uncertainty/product-implied-intervals.py
"""
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 316
X0, X1 = 178, 640                # pixel columns of the ends of the axis
LO, HI = 57.0, 59.2              # area at the ends of the axis, cm^2
YA = 262                         # pixel row of the axis
SIDES = ((4.7, 0.05), (12.35, 0.005))
low = (SIDES[0][0] - SIDES[0][1]) * (SIDES[1][0] - SIDES[1][1])
high = (SIDES[0][0] + SIDES[0][1]) * (SIDES[1][0] + SIDES[1][1])
product = SIDES[0][0] * SIDES[1][0]
# written form, central value, half a unit of the last digit
WRITTEN = [("58.045", 58.045, 0.0005), ("58.0", 58.0, 0.05), ("58", 58.0, 0.5), ("6 × 10¹", 60.0, 5.0)]
REMARKS = ["claims far too much", "still too much", "about right", "says too little (55 to 65)"]


def px(a):
    return X0 + (a - LO) / (HI - LO) * (X1 - X0)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
out.append(f'<rect x="{px(low):.1f}" y="44" width="{px(high) - px(low):.1f}" height="{YA - 44}" '
           f'fill="{RED}" fill-opacity="0.08"/>')
out.append(f'<path d="M{px(product):.1f} 44V{YA}" stroke="{RED}" stroke-dasharray="3 4"/>')
out.append(f'<rect x="{px(low):.1f}" y="44" width="{px(high) - px(low):.1f}" height="16" fill="{RED}"/>')
out.append(f'<text x="{px(low):.1f}" y="34" text-anchor="middle">{low:.2f}</text>')
out.append(f'<text x="{px(high):.1f}" y="34" text-anchor="middle">{high:.2f}</text>')
out.append(f'<text x="{px(product):.1f}" y="34" text-anchor="middle">{product:.3f}</text>')
out.append(f'<text x="{X0 - 14}" y="57" text-anchor="end">possible areas</text>')
for i, ((label, centre, half), remark) in enumerate(zip(WRITTEN, REMARKS)):
    y = 88 + 42 * i
    a, b = max(centre - half, LO), min(centre + half, HI)
    out.append(f'<rect x="{px(a):.1f}" y="{y}" width="{max(px(b) - px(a), 2):.1f}" height="14" '
               f'fill="{BLUE}" fill-opacity="0.75"/>')
    if centre - half < LO:       # runs off both ends of the axis
        out.append(f'<path d="M{X0 - 9} {y + 7}l10 -8v16zM{X1 + 9} {y + 7}l-10 -8v16z" fill="{BLUE}"/>')
    out.append(f'<text x="{X0 - 14}" y="{y + 12}" text-anchor="end">written {label}</text>')
    x_text = px(58.05) + 14 if i < 2 else px(58.0) + 12
    out.append(f'<text x="{x_text:.1f}" y="{y + (12 if i < 2 else 29)}">{remark}</text>')
ticks = "".join(f"M{px(57 + 0.5 * i):.1f} {YA}v6" for i in range(5))
out.append(f'<path d="M{X0} {YA}H{X1}{ticks}" fill="none" stroke="{INK}"/>')
for i in range(5):
    out.append(f'<text x="{px(57 + 0.5 * i):.1f}" y="{YA + 21}" text-anchor="middle">{57 + 0.5 * i:.1f}</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="{YA + 43}" text-anchor="middle">area of the plate (cm²)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
