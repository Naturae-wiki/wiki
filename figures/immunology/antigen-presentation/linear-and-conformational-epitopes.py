"""Linear and conformational epitopes on a folded and an unfolded protein, and a T cell epitope.

A chain of 24 beads (each standing for a few residues) is drawn folded and stretched out. Beads
9-11 are a linear epitope; beads 3, 16 and 21 meet only in the folded chain and form a
conformational epitope.
Used by content/immunology/antigen-presentation/antigens-and-epitopes.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/antigen-presentation/linear-and-conformational-epitopes.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 400
LIN, CONF = (9, 10, 11), (3, 16, 21)
FOLD = [(60, 190), (68, 168), (80, 148), (100, 134), (104, 158), (98, 182), (92, 206), (100, 228), (120, 242),
        (142, 250), (165, 250), (188, 242), (206, 226), (196, 206), (172, 200), (150, 184), (125, 134),
        (146, 158), (170, 174), (194, 180), (174, 150), (150, 134), (172, 126), (198, 140)]
# order the chain so that beads 3, 16 and 21 lie side by side on the upper edge
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, extra=""):
    o.append(f'<text x="{x}" y="{y}" {extra}>{s}</text>')


def chain(pts):
    o.append(f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{INK}" stroke-width="2"/>')
    for i, (x, y) in enumerate(pts):
        if i in CONF:
            o.append(f'<rect x="{x - 9}" y="{y - 9}" width="18" height="18" fill="{RED}" stroke="{INK}"/>')
        elif i in LIN:
            o.append(f'<circle cx="{x}" cy="{y}" r="10" fill="{BLUE}" stroke="{INK}"/>')
        else:
            o.append(f'<circle cx="{x}" cy="{y}" r="6" fill="white" stroke="{INK}"/>')


def antibody(x, y, s, c):
    """Y shape whose two arms point up (s = -1) or down (s = 1); one arm tip is at (x, y)."""
    o.append(f'<path d="M{x} {y}L{x + 24} {y - 30 * s}L{x + 48} {y}M{x + 24} {y - 30 * s}V{y - 58 * s}" '
             f'fill="none" stroke="{c}" stroke-width="7" stroke-linecap="round"/>')


text(135, 22, "Folded antigen", 'text-anchor="middle" font-weight="bold" font-size="13"')
chain(FOLD)
antibody(125, 113, 1, RED)
antibody(165, 268, -1, BLUE)
text(192, 70, "binds three", f'fill="{RED}"')
text(192, 85, "distant parts", f'fill="{RED}"')
text(20, 296, "binds one", f'fill="{BLUE}"')
text(20, 311, "continuous stretch", f'fill="{BLUE}"')

o.append(f'<path d="M262 190H322m-9 -6l9 6l-9 6" fill="none" stroke="{INK}" stroke-width="1.8"/>')
text(292, 178, "unfold", 'text-anchor="middle"')

text(505, 22, "Unfolded (denatured) antigen", 'text-anchor="middle" font-weight="bold" font-size="13"')
LINE = [(346 + 13 * i, 160 + (5 if i % 2 else -5)) for i in range(24)]
chain(LINE)
antibody(LINE[10][0], 186, -1, BLUE)
text(505, 95, "the three red squares are now far apart:", f'text-anchor="middle" fill="{RED}"')
text(505, 111, "that antibody no longer binds", f'text-anchor="middle" fill="{RED}"')
text(548, 215, "still binds", f'fill="{BLUE}"')

# T cell epitope
o.append(f'<path d="M340 262H660" stroke="{INK}" stroke-width="0.6" stroke-dasharray="3 3"/>')
text(505, 281, "What a T cell sees: a peptide on an MHC molecule", 'text-anchor="middle" font-weight="bold" font-size="11"')
o.append(f'<path d="M430 312q8 22 30 22h70q22 0 30 -22v34q0 10 -10 10h-110q-10 0 -10 -10z" fill="{OCHRE}" fill-opacity="0.25" stroke="{OCHRE}" stroke-width="1.8"/>')
for i in range(9):
    o.append(f'<circle cx="{459 + 9 * i}" cy="322" r="5" fill="{GREEN}" stroke="{INK}"/>')
o.append(f'<path d="M484 356v18M506 356v18" stroke="{OCHRE}" stroke-width="4"/>')
o.append(f'<path d="M350 376H650" stroke="{INK}" stroke-width="2"/>')
text(575, 325, "peptide", f'fill="{GREEN}"')
text(575, 348, "MHC groove", f'fill="{OCHRE}"')
text(650, 392, "surface of the presenting cell", 'text-anchor="end" font-size="11"')

o.append(f'<rect x="20" y="342" width="14" height="14" fill="{RED}" stroke="{INK}"/>')
text(42, 354, "conformational B cell epitope")
o.append(f'<circle cx="27" cy="374" r="8" fill="{BLUE}" stroke="{INK}"/>')
text(42, 378, "linear B cell epitope")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
