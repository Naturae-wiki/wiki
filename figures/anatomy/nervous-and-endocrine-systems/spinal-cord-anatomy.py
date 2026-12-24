"""Cord segments against vertebrae, and a cross-section of the cord with its roots.

Used by content/anatomy/nervous-and-endocrine-systems/spinal-cord-anatomy.md.
Left: cumulative lengths from Frostell et al. 2016 (doi 10.3389/fneur.2016.00238), the
vertebral column scaled by 1.29 so that the cord ends at the lower edge of vertebra L1.
Drawn to scale vertically only. Right: diagram, not to scale.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/anatomy/nervous-and-endocrine-systems/spinal-cord-anatomy.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
CORD = dict(zip("C1 C2 C3 C4 C5 C6 C7 C8 T1 T2 T3 T4 T5 T6 T7 T8 T9 T10 T11 T12 L1 L2 L3 L4 L5 S1 S2 S3 S4 S5".split(),
                (1.6, 3.9, 7.3, 10.8, 14.3, 17.6, 20.8, 24.1, 27.7, 31.6, 36, 41, 46.1, 51.8, 57.4, 62.7, 67.8, 72.4, 76.7, 80.6, 84.2, 87, 89.4, 91.6, 93.3, 94.9, 96.4, 97.8, 99.1, 100)))
VERT = dict(zip("C1 C2 C3 C4 C5 C6 C7 T1 T2 T3 T4 T5 T6 T7 T8 T9 T10 T11 T12 L1 L2 L3 L4 L5".split(),
                (3.2, 6.4, 9.1, 11.9, 14.6, 17.2, 20.2, 23.6, 27.3, 31.1, 34.9, 38.8, 42.9, 47.3, 51.7, 56.3, 61.2, 66.2, 71.7, 77.3, 83.1, 88.8, 94.6, 100)))
SC = 1.29
W, H = 680, 440
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">',
     f'<defs><marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#2b2724"/></marker></defs>']
B = ' font-weight="bold"'
S11 = ' font-size="11"'


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


def Y(p):
    return round(56 + p * 2.85)


text(140, 18, "Segments and vertebrae", "middle", extra=B)
text(84, 42, "cord segment", "middle", BLUE)
text(208, 42, "vertebra", "middle", OCHRE)
CX, VX = 105, 175
prev, regs = 0, {"C": BLUE, "T": "#fff", "L": BLUE, "S": "#fff"}
ends = {}
for n, p in CORD.items():
    ends[n] = (prev, p)
    prev = p
for r, a, b in (("C", 0, CORD["C8"]), ("T", CORD["C8"], CORD["T12"]), ("L", CORD["T12"], CORD["L5"]), ("S", CORD["L5"], 100)):
    o.append(f'<rect x="{CX}" y="{Y(a)}" width="22" height="{Y(b) - Y(a)}" fill="{regs[r]}" fill-opacity="0.3" stroke="{BLUE}" stroke-width="1.5"/>')
    text(CX - 8, (Y(a) + Y(b)) // 2 + 4, {"C": "cervical C1–C8", "T": "thoracic T1–T12", "L": "lumbar L1–L5", "S": "sacral S1–S5"}[r], "end", BLUE, S11)
prev = 0
for n, p in VERT.items():
    a, b = Y(prev * SC), Y(p * SC)
    o.append(f'<rect x="{VX}" y="{a + 1}" width="26" height="{b - a - 2}" rx="2" fill="none" stroke="{OCHRE}"/>')
    if n in ("C1", "C7", "T1", "T6", "T12", "L1", "L3", "L5"):
        text(VX + 32, (a + b) // 2 + 4, n, "start", OCHRE, S11)
    prev = p
# roots: middle of cord segment to level of exit
for n, ex in (("C5", VERT["C4"]), ("T6", VERT["T6"]), ("L1", VERT["L1"]), ("L5", VERT["L5"]), ("S1", None)):
    if ex is None:
        continue
    a, b = ends[n]
    o.append(f'<path d="M{CX + 22} {Y((a + b) / 2)}L{VX - 14} {Y(ex * SC) - 8}L{VX - 2} {Y(ex * SC)}" fill="none" stroke="{RED}" stroke-width="2"/>')
for n, x, y in (("C5", 140, 86), ("T6", 140, 190), ("L1", 138, 294), ("L5", 126, 394)):
    text(x, y, n, c=RED, extra=S11)
text(14, 390, "red: roots of", c=RED, extra=S11)
text(14, 405, "C5, T6, L1, L5", c=RED, extra=S11)
# cross-section
cx, cy = 465, 170
text(465, 18, "Cross-section, thoracic level", "middle", extra=B)
text(465, 42, "back (posterior)", "middle")
o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="150" ry="112" fill="none" stroke="{INK}" stroke-width="3"/>')
o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="143" ry="105" fill="none" stroke="{INK}" stroke-dasharray="3 4"/>')
o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="92" ry="70" fill="#fff" stroke="{BLUE}" stroke-width="2.5"/>')
# grey butterfly, right half mirrored
half = [(0, -8), (14, -10), (30, -36), (44, -52), (50, -46), (40, -20), (36, -4), (48, 4), (44, 12), (56, 26), (48, 44), (30, 46), (16, 32), (12, 12), (0, 8)]
pts = half + [(-x, y) for x, y in reversed(half)]
o.append(f'<polygon points="{" ".join(f"{cx + x},{cy + y}" for x, y in pts)}" fill="{INK}" fill-opacity="0.25" stroke="{INK}"/>')
o.append(f'<circle cx="{cx}" cy="{cy}" r="4" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
o.append(f'<path d="M{cx} {cy - 70}V{cy - 12}" stroke="{BLUE}" stroke-width="1.5"/><path d="M{cx - 5} {cy + 69}L{cx} {cy + 26}L{cx + 5} {cy + 69}" fill="#fff" stroke="{BLUE}" stroke-width="2"/>')
for s in (-1, 1):
    # dorsal root with ganglion, ventral root, spinal nerve
    o.append(f'<path d="M{cx + 50 * s} {cy - 54}Q{cx + 110 * s} {cy - 70} {cx + 156 * s} {cy - 14}" fill="none" stroke="{GREEN}" stroke-width="3"/>')
    o.append(f'<path d="M{cx + 50 * s} {cy + 46}Q{cx + 110 * s} {cy + 62} {cx + 156 * s} {cy + 14}" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="8 4"/>')
    o.append(f'<path d="M{cx + 156 * s} {cy - 14}L{cx + 176 * s} {cy}L{cx + 200 * s} {cy}M{cx + 156 * s} {cy + 14}L{cx + 176 * s} {cy}" fill="none" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<ellipse cx="{cx + 133 * s}" cy="{cy - 39}" rx="15" ry="9" transform="rotate({40 * s} {cx + 133 * s} {cy - 39})" fill="#fff" stroke="{GREEN}" stroke-width="2.5"/>')
for x, y, s in ((465, 132, "1"), (532, 178, "2"), (486, 228, "3"), (497, 137, "4"), (500, 204, "5"), (505, 178, "6")):
    o.append(f'<circle cx="{x}" cy="{y}" r="8" fill="#fff" stroke="{INK}"/>')
    text(x, y + 4, s, "middle", extra=S11 + B)
text(465, 300, "front (anterior)", "middle")
for i, (l, r) in enumerate((("1 posterior column", "4 posterior horn"), ("2 lateral column", "5 anterior horn"), ("3 anterior column", "6 lateral horn"))):
    text(290, 324 + 17 * i, l)
    text(490, 324 + 17 * i, r)
text(290, 378, "green solid: dorsal (sensory) root, with ganglion", c=GREEN)
text(290, 395, "red dashed: ventral (motor) root", c=RED)
text(290, 412, "black: spinal nerve; outer ring: dura (solid) and")
text(290, 429, "arachnoid (dashed); pia lies on the cord (blue)")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
if __name__ == "__main__":
    v = 0
    for n, p in VERT.items():
        a, b = v * SC, p * SC
        segs = [s for s, (x, y) in ends.items() if x < b - 0.05 and y > a + 0.05]
        print(n, round(a, 1), round(b, 1), segs[:1], segs[-1:])
        v = p
    for n, ex in (("C5", "C4"), ("T6", "T6"), ("L1", "L1"), ("L5", "L5")):
        print("root", n, round(VERT[ex] * SC - sum(ends[n]) / 2, 1), "% ->", round(0.45 * (VERT[ex] * SC - sum(ends[n]) / 2), 1), "cm")
