"""Junctions between two columnar epithelial cells and the two routes across the sheet.

Order from the apex: tight junction, adherens junction, desmosome, gap junction; hemidesmosomes
at the base. Schematic, not to scale: the gap between the cells is greatly widened.
Used by content/anatomy/tissues/epithelial-tissue.md.
Run: python figures/anatomy/tissues/epithelial-junctions.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
LIV = "#e3ebf1"
T, B = 70, 340                         # apical and basal level
L0, L1, R0, R1 = 150, 292, 308, 450    # sides of the two cells
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 400" width="680" height="400" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       '<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" '
       f'orient="auto"><path d="M0 0L8 4L0 8z" fill="{INK}"/></marker></defs>']
for a, b in ((L0, L1), (R0, R1)):
    top = "".join(f"v-12h7v12h{k}" for k in [8] * 8 + [0])
    pad = (b - a - (7 * 9 + 8 * 8)) // 2
    end = b - (a + pad + 7 * 9 + 8 * 8)
    out.append(f'<path d="M{a} {B}V{T}h{pad}{top}h{end}V{B}z" fill="{LIV}" stroke="{INK}" stroke-width="1.5"/>')
for cx in (238, 362):
    out.append(f'<ellipse cx="{cx}" cy="262" rx="19" ry="30" fill="#fff" stroke="{BLUE}" stroke-width="2"/>')
out.append(f'<path d="M130 {B + 14}H470" stroke="{RED}" stroke-width="6"/>')
# tight junction: membranes meet
out.append(f'<path d="M{L1} 86H{R0}M{L1} 93H{R0}M{L1} 100H{R0}" stroke="{RED}" stroke-width="4"/>')
# adherens junction with actin
out.append(f'<path d="M{L1} 122H{R0}M{L1} 129H{R0}M{L1} 136H{R0}" stroke="{GREEN}" stroke-width="2"/>'
           f'<path d="M{L1 - 38} 122H{L1}M{L1 - 38} 129H{L1}M{L1 - 38} 136H{L1}M{R0} 122h38M{R0} 129h38M{R0} 136h38" '
           f'stroke="{GREEN}" stroke-dasharray="3 2"/>')
# desmosome: two plaques, keratin filaments
out.append(f'<path d="M{L1} 166H{R0}M{L1} 173H{R0}M{L1} 180H{R0}M{L1} 187H{R0}" stroke="{OCHRE}" stroke-width="2"/>'
           f'<rect x="{L1 - 6}" y="162" width="6" height="30" fill="{OCHRE}"/><rect x="{R0}" y="162" width="6" height="30" fill="{OCHRE}"/>'
           f'<path d="M{L1 - 6} 168q-24 -8 -34 -2M{L1 - 6} 177h-36M{L1 - 6} 186q-24 8 -34 2M{R0 + 6} 168q24 -8 34 -2M{R0 + 6} 177h36M{R0 + 6} 186q24 8 34 2" fill="none" stroke="{OCHRE}" stroke-width="1.5"/>')
# gap junction: paired channels
for y in (216, 226, 236):
    out.append(f'<path d="M{L1 - 4} {y}H{R0 + 4}M{L1 - 4} {y + 5}H{R0 + 4}" stroke="{BLUE}" stroke-width="2"/>')
# hemidesmosomes
for x in (206, 264, 338, 420):
    out.append(f'<rect x="{x - 12}" y="{B - 6}" width="24" height="6" fill="{OCHRE}"/>'
               f'<path d="M{x - 6} {B}v11M{x} {B}v11M{x + 6} {B}v11" stroke="{INK}" stroke-width="1.5"/>')
# routes
out.append(f'<path d="M176 34V376" stroke="{INK}" stroke-width="2" marker-end="url(#a)" fill="none"/>'
           f'<path d="M300 34V376" stroke="{INK}" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#a)" fill="none"/>')
out.append('<g text-anchor="middle"><text x="176" y="26">transcellular route</text>'
           '<text x="300" y="26">paracellular route</text></g>')
# labels with leader lines on the right
LAB = [(93, RED, "Tight junction", "seals; selective pores"),
       (129, GREEN, "Adherens junction", "belt linked to actin"),
       (177, OCHRE, "Desmosome", "spot linked to keratin"),
       (229, BLUE, "Gap junction", "channels between cells"),
       (337, OCHRE, "Hemidesmosome", "holds cell to matrix")]
for y, col, a, b in LAB:
    x = 434 if y == 337 else (350 if col in (GREEN, OCHRE) else R0 + 6)
    out.append(f'<path d="M{x} {y}H474" stroke="{col}"/><text x="480" y="{y}" font-weight="bold">{a}</text>'
               f'<text x="480" y="{y + 14}" font-size="11">{b}</text>')
out.append(f'<text x="142" y="{T + 3}" text-anchor="end">apical face,</text><text x="142" y="{T + 18}" text-anchor="end">microvilli</text>'
           f'<text x="142" y="262" text-anchor="end">nucleus</text><path d="M146 258H219" stroke="{INK}" stroke-width=".8"/>'
           f'<text x="124" y="{B - 4}" text-anchor="end">basal face</text>'
           f'<text x="124" y="{B + 18}" text-anchor="end">basement</text><text x="124" y="{B + 32}" text-anchor="end">membrane</text>')
out.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
