"""Gram-positive and gram-negative envelopes in cross-section, with a detail of peptidoglycan.

Schematic, not to scale (peptidoglycan is several times thicker, relative to the membranes, in many
gram-positive walls). Used by content/microbiology/bacteria/bacterial-cell-wall.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/microbiology/bacteria/gram-envelopes.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 700, 520
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round" stroke-linecap="round">']


def path(d, color=INK, w=1.6, extra=""):
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}"{extra}/>')


def text(x, y, s, anchor="start", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def leaflet(x0, x1, y, tail, color=BLUE, skip=()):
    """Row of lipid heads (round-capped dots) at y with tails of length tail (sign = direction)."""
    xs = [x for x in range(x0, x1, 12) if not any(a <= x <= b for a, b in skip)]
    path("".join(f"M{x} {y}h0" for x in xs), color, 8)
    path("".join(f"M{x} {y}v{tail}" for x in xs), color, 1.4)


def pg(x0, x1, y):
    """One glycan strand, drawn as alternating links."""
    path(f"M{x0} {y}H{x1}", OCHRE, 6, ' stroke-dasharray="8 8"')
    path(f"M{x0} {y}H{x1}", OCHRE, 1.6)


text(165, 22, "Gram-positive", "middle", ' font-weight="bold" font-size="14"')
text(505, 22, "Gram-negative", "middle", ' font-weight="bold" font-size="14"')

# --- gram-positive ---
rows = list(range(88, 209, 20))
for a, b in zip(rows, rows[1:]):
    off = 0 if (a // 20) % 2 else 14
    path("".join(f"M{x} {a}V{b}" for x in range(30 + off, 216, 28)), OCHRE, 1.4)
for y in rows:
    pg(22, 216, y)
for x in (58, 114, 170):
    path(f"M{x} 128q7 -10 0 -20t0 -20t0 -20t0 -14", GREEN, 2.6)
for x in (82, 142):
    path(f"M{x} 232q7 -11 0 -22t0 -22t0 -22t0 -22", GREEN, 2.6, ' stroke-dasharray="5 4"')
leaflet(24, 218, 238, 14)
leaflet(24, 218, 268, -14)

# --- gram-negative ---
X0, X1 = 366, 562
for x in range(X0 + 2, X1, 12):
    if not 448 <= x <= 482:
        path(f"M{x} 84q4 -6 0 -12t0 -12t0 -12", RED, 1.6)
leaflet(X0 + 2, X1, 90, 13, RED, [(448, 482)])
leaflet(X0 + 2, X1, 118, -13, BLUE, [(448, 482)])
out.append(f'<path d="M448 82h9v44h-9zM473 82h9v44h-9z" fill="{GREEN}"/>')
path("M465 66V140m-4 -7l4 7l4 -7", INK, 1.4)
pg(X0, X1, 178)
leaflet(X0 + 2, X1, 238, 14)
leaflet(X0 + 2, X1, 268, -14)

# labels, gram-positive
for y, s, tx, ty in [(62, "wall teichoic acid", 176, 66), (132, "peptidoglycan,", 218, 128),
                     (196, "lipoteichoic acid", 147, 198), (256, "cytoplasmic", 218, 253)]:
    path(f"M224 {y - 4}L{tx} {ty}", INK, 0.8)
    text(228, y, s, extra=' font-size="11"')
text(228, 270, "membrane", extra=' font-size="11"')
text(228, 146, "20 to 80 nm", extra=' font-size="11"')
# labels, gram-negative
for y, s, tx, ty in [(60, "lipopolysaccharide", 556, 62), (96, "outer membrane", 562, 103),
                     (182, "peptidoglycan,", 562, 178), (256, "cytoplasmic", 562, 253)]:
    path(f"M568 {y - 4}L{tx} {ty}", INK, 0.8)
    text(572, y, s, extra=' font-size="11"')
text(572, 196, "a few nm, thin", extra=' font-size="11"')
text(572, 270, "membrane", extra=' font-size="11"')
text(465, 56, "porin", "middle", ' font-size="11"')
text(464, 210, "periplasm", "middle", ' font-style="italic"')
text(18, 48, "outside", extra=' font-style="italic" font-size="11"')
text(120, 296, "cytoplasm", "middle", ' font-style="italic"')
text(464, 296, "cytoplasm", "middle", ' font-style="italic"')

# --- detail of the mesh ---
path("M18 312H682", INK, 0.6, ' stroke-dasharray="4 4"')
text(18, 334, "Detail of peptidoglycan: two sugar strands and one cross-link", extra=' font-weight="bold"')
for y in (366, 474):
    path(f"M60 {y}H410", OCHRE, 3)
    for k in range(6):
        x = 82 + 60 * k
        name = "NAM" if k % 2 else "NAG"
        out.append(f'<rect x="{x - 20}" y="{y - 12}" width="40" height="24" rx="{3 if k % 2 else 12}" fill="#fff" stroke="{OCHRE}" stroke-width="2"/>')
        text(x, y + 4, name, "middle", ' font-size="11"')
path("M142 378v20M142 462v-20M382 378v20M382 462v-20", BLUE, 6, ' stroke-dasharray="1 9"')
path("M262 378v26M262 462v-26", BLUE, 6, ' stroke-dasharray="1 9"')
path("M262 408V434", RED, 4)
path("M430 424L272 421", INK, 0.8)
text(436, 420, "cross-link between peptides, made by")
text(436, 435, "penicillin-binding proteins; blocked by")
text(436, 450, "penicillins and cephalosporins")
path("M430 376L355 371", INK, 0.8)
path("M352 354v24", INK, 2, ' stroke-dasharray="3 3"')
text(436, 372, "bond between sugars,")
text(436, 387, "cut by lysozyme")
text(18, 506, "NAG: N-acetylglucosamine. NAM: N-acetylmuramic acid. Dots: amino acids of the peptide stems.", extra=' font-size="11"')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
