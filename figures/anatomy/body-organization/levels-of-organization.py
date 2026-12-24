"""Levels of organisation of the human body, followed through the stomach example of the page.

Left: the six levels as a ladder, each built from units of the level below. Right: what each
level is in the stomach example. Bottom: the chemical level as a bar of body mass by element
(oxygen 65 %, carbon 18.5 %, hydrogen 9.5 %, nitrogen 3.2 %, the rest computed as 100 % minus
their sum), widths proportional to the percentages.
Used by content/anatomy/body-organization/levels-of-organization.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/anatomy/body-organization/levels-of-organization.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 440
# Top to bottom: level, example in the stomach thread.
LEVELS = [
    ("Organism", "the whole person: all systems depend on one another"),
    ("Organ system", "digestive system: tract, liver, pancreas"),
    ("Organ", "stomach: four tissue types in layers"),
    ("Tissue", "epithelium, connective tissue, smooth muscle, nerve plexuses"),
    ("Cell", "columnar epithelial cell secreting mucus, acid, enzymes"),
    ("Chemical", "water, ions, proteins and other macromolecules"),
]
ELEMENTS = [("O", 65.0, RED), ("C", 18.5, BLUE), ("H", 9.5, GREEN), ("N", 3.2, OCHRE)]
ELEMENTS.append(("other", round(100 - sum(p for _, p, _ in ELEMENTS), 1), "#ffffff"))

BX, BW, BH, STEP, TOP = 30, 160, 36, 50, 16
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
for i, (level, example) in enumerate(LEVELS):
    y = TOP + i * STEP
    shade = 0.10 + 0.13 * (len(LEVELS) - 1 - i)          # darker towards the organism
    out.append(f'<rect x="{BX}" y="{y}" width="{BW}" height="{BH}" rx="4" fill="{BLUE}" '
               f'fill-opacity="{shade:.2f}" stroke="{INK}"/>')
    out.append(f'<text x="{BX + BW // 2}" y="{y + 23}" text-anchor="middle" '
               f'font-weight="bold">{level}</text>')
    out.append(f'<path d="M{BX + BW + 6} {y + BH // 2}H{BX + BW + 26}" stroke="{INK}" '
               f'stroke-dasharray="3 3"/>')
    out.append(f'<text x="{BX + BW + 32}" y="{y + 23}">{example}</text>')
    if i < len(LEVELS) - 1:                                # arrow up: "is built into"
        xa, y1, y2 = BX + BW // 2, y + STEP - 1, y + BH + 1
        out.append(f'<path d="M{xa} {y1}V{y2 + 2}M{xa - 4} {y2 + 7}L{xa} {y2}L{xa + 4} {y2 + 7}" '
                   f'stroke="{INK}" fill="none"/>')

# Chemical level as body mass by element.
y0, x0, x1 = TOP + len(LEVELS) * STEP + 34, 30, 650
out.append(f'<text x="{x0}" y="{y0 - 10}">Chemical level: share of body mass by element '
           f'(the four main elements make {100 - ELEMENTS[-1][1]:.1f} %)</text>')
x, small = x0, 0
for name, pct, fill in ELEMENTS:
    w = round(pct / 100 * (x1 - x0))
    out.append(f'<rect x="{x}" y="{y0}" width="{w}" height="30" fill="{fill}" '
               f'fill-opacity="0.85" stroke="{INK}"/>')
    label = f"{name} {pct:g} %"
    if w > 90:
        out.append(f'<text x="{x + w // 2}" y="{y0 + 20}" text-anchor="middle" '
                   f'fill="#ffffff">{label}</text>')
    else:                                                  # staggered label with a leader
        yl = y0 + 50 + 18 * small
        out.append(f'<path d="M{x + w // 2} {y0 + 30}V{yl - 4}" stroke="{INK}"/>')
        out.append(f'<text x="{x + w // 2 - 6}" y="{yl + 4}" text-anchor="end">{label}</text>')
        small += 1
    x += w
out.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
