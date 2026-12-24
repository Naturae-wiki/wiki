"""The combinatorial code of smell, the sorting of its fibres, and the cells of a taste bud.

Used by content/neuroscience/sensory-systems/chemical-senses.md.
Panel A: responses computed from an invented table of sensitivities; a receptor counts as
active when concentration x sensitivity reaches 1. Panels B and C are schematic.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/sensory-systems/chemical-senses.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 348
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">']
B = ' font-weight="bold"'
S = ' font-size="11"'


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


# A: sensitivities of eight receptors to three odorants (invented)
SENS = {"odour 1": [2, 0, 0, 1.5, 0, 0.2, 0, 0], "odour 2": [0, 3, 0, 1.2, 0, 0, 2, 0], "odour 3": [0, 0, 1.1, 0, 0, 2, 0.3, 1.4]}
rows = [("odour 1", 1, "odour 1"), ("odour 2", 1, "odour 2"), ("odour 3", 1, "odour 3"), ("odour 3", 5, "odour 3,")]
text(12, 18, "A. Smell: a code of patterns", extra=B)
text(156, 46, "receptor type", "middle")
for j in range(8):
    text(86 + 20 * j, 64, "abcdefgh"[j], "middle", extra=S)
for i, (n, conc, lab) in enumerate(rows):
    y = 86 + 36 * i
    text(12, y + 4, lab, extra=S)
    if conc > 1:
        text(12, y + 18, "stronger", extra=S)
    act = [conc * s >= 1 for s in SENS[n]]
    print(lab, conc, "".join("abcdefgh"[j] for j in range(8) if act[j]))
    for j, on in enumerate(act):
        o.append(f'<circle cx="{86 + 20 * j}" cy="{y}" r="7" fill="{BLUE if on else "none"}" stroke="{BLUE if on else INK}" stroke-width="{2 if on else 1}"/>')
o.append(f'<circle cx="20" cy="250" r="7" fill="{BLUE}"/>')
text(34, 254, "active")
o.append(f'<circle cx="100" cy="250" r="7" fill="none" stroke="{INK}"/>')
text(114, 254, "silent")
text(12, 284, "Receptor d answers two odours;", extra=S)
text(12, 300, "every odour excites several types.", extra=S)

# B: scattered neurons, sorted axons
text(262, 18, "B. Axons are sorted", extra=B)
cells = [(284, "a"), (306, "b"), (328, "c"), (350, "b"), (372, "a"), (394, "c"), (416, "a"), (438, "b")]
glom = {"a": (300, RED, ""), "b": (361, BLUE, ' stroke-dasharray="7 4"'), "c": (422, GREEN, ' stroke-dasharray="2 4"')}
o.append(f'<path d="M272 196H450" stroke="{OCHRE}" stroke-width="7" stroke-dasharray="14 9" stroke-linecap="butt"/>')
for x, k in cells:
    gx, c, d = glom[k]
    o.append(f'<path d="M{x} 246V206C{x} 160 {gx} 170 {gx} 116" fill="none" stroke="{c}" stroke-width="1.8"{d}/>')
    o.append(f'<path d="M{x} 262v14M{x - 3} 262l-4 13M{x + 3} 262l4 13" stroke="{c}"/>')
    o.append(f'<circle cx="{x}" cy="254" r="9" fill="#fff" stroke="{c}" stroke-width="2"/>')
    text(x, 258, k, "middle", c, S)
for k, (gx, c, d) in glom.items():
    o.append(f'<path d="M{gx} 90V62" stroke="{INK}" stroke-width="2"/><path d="M{gx} 54l-5 9h10z"/>')
    o.append(f'<circle cx="{gx}" cy="104" r="15" fill="#fff" stroke="{c}" stroke-width="3"/>')
    text(gx, 108, k, "middle", c, B)
text(361, 46, "mitral and tufted cells to cortex", "middle", extra=S)
text(361, 336, "large circles: glomeruli in the olfactory bulb", "middle", extra=S)
text(361, 296, "neurons scattered in the nose", "middle", extra=S)
text(361, 318, "thick broken line: skull (cribriform plate)", "middle", extra=S)

# C: taste bud
text(500, 18, "C. Taste: a few channels", extra=B)
text(584, 46, "saliva", "middle", extra=S)
o.append(f'<path d="M500 64H562M606 64H668" stroke="{INK}" stroke-width="3"/>')
for x0, x1, x2, x3, c, n in ((562, 577, 578, 508, BLUE, "II"), (577, 591, 610, 558, OCHRE, "I"), (591, 606, 660, 590, RED, "III")):
    o.append(f'<path d="M{x0} 60C{x3} 110 {x3} 170 {(x3 + x2) // 2 - 10} 206H{(x3 + x2) // 2 + 10}C{x2} 170 {x2} 110 {x1} 60Z" fill="{c}" fill-opacity=".2" stroke="{c}" stroke-width="2"/>')
for x, n, c in ((543, "II", BLUE), (584, "I", OCHRE), (625, "III", RED)):
    text(x, 140, n, "middle", c, B)
for x, c in ((543, BLUE), (625, RED)):
    o.append(f'<path d="M{x} 212V240" stroke="{c}" stroke-width="3"/>')
text(500, 262, "II: sweet, umami", c=BLUE, extra=S)
text(500, 277, "or bitter; sends ATP", c=BLUE, extra=S)
text(500, 297, "III: sour (H⁺)", c=RED, extra=S)
text(500, 317, "I: support", c=OCHRE, extra=S)
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
