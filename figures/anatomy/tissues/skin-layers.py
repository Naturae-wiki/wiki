"""Section through hairy skin with its appendages, and an enlarged strip of epidermis.

Schematic, not to scale: the epidermis is drawn several times too thick for its depth.
Used by content/anatomy/tissues/integumentary-system.md.
Run: python figures/anatomy/tissues/skin-layers.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
CORN, LIVE, DERM, FAT = "#efe3c8", "#cfdde8", "#f6e4dd", "#fbf3dc"
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 440" width="680" height="440" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L8 4L0 8z" fill="{INK}"/></marker></defs>']
L, R = 100, 420
# hypodermis, dermis, living epidermis (wavy lower border), dead layer
wave = f"M{L} 96" + "".join("q20 -28 40 0" if i % 2 else "q20 28 40 0" for i in range(8))
out.append(f'<rect x="{L}" y="318" width="320" height="92" fill="{FAT}"/><rect x="{L}" y="60" width="320" height="258" fill="{DERM}"/>'
           f'<path d="{wave}V60H{L}z" fill="{LIVE}" stroke="{BLUE}" stroke-width="1.5"/>'
           f'<rect x="{L}" y="46" width="320" height="15" fill="{CORN}" stroke="{INK}"/>')
# fat cells
for i, y in enumerate((338, 366, 394)):
    out += [f'<circle cx="{x}" cy="{y}" r="13" fill="#fff" stroke="{OCHRE}"/>' for x in range(118 + 14 * (i % 2), 412, 28)
            if not (y == 366 and 330 < x < 400)]
# collagen fibres
out.append(f'<g fill="none" stroke="{OCHRE}" stroke-width="2.5" opacity=".6">' + "".join(
    f'<path d="M{x} {y}q12 -8 24 0t24 0"/>' for x, y in ((108, 150), (112, 196), (106, 240), (112, 284), (176, 168), (178, 226), (176, 292), (286, 268), (352, 168), (356, 226), (362, 288))) + "</g>")
# larger vessels and capillary loops
out.append(f'<g fill="none"><path d="M334 362H400" stroke="{RED}" stroke-width="6"/><path d="M334 374H400" stroke="{BLUE}" stroke-width="6"/>'
           f'<path d="M396 362V130H156" stroke="{RED}" stroke-width="2"/><path d="M404 374V138H164" stroke="{BLUE}" stroke-width="2" stroke-dasharray="5 3"/>')
for x in (160, 320):
    out.append(f'<path d="M{x - 4} 130V102q4 -8 8 0" stroke="{RED}" stroke-width="2"/><path d="M{x + 4} 102V138" stroke="{BLUE}" stroke-width="2" stroke-dasharray="5 3"/>')
out.append('</g>')
# hair, follicle, sebaceous gland, arrector pili
out.append(f'<path d="M264 58L252 300q2 16 -14 16q-14 0 -12 -18L246 58z" fill="{LIVE}" stroke="{BLUE}" stroke-width="1.5"/>'
           f'<path d="M239 304L262 16" stroke="{INK}" stroke-width="5"/>'
           f'<path d="M259 140q12 -14 24 -4q18 2 12 18q4 16 -14 16q-14 4 -18 -10z" fill="#ead6a4" stroke="{OCHRE}" stroke-width="1.5"/>'
           f'<path d="M254 232L336 112" stroke="{RED}" stroke-width="6" opacity=".75"/>')
# sweat gland
out.append(f'<path d="M140 46q-6 8 0 16t0 16t0 16t0 16V262q-20 0 -20 10t24 8t24 8t-24 8t-24 6t24 4h14" fill="none" stroke="{GREEN}" stroke-width="4" stroke-linejoin="round"/>')
# left labels
out.append(f'<g font-weight="bold"><text x="6" y="72">Epidermis</text><text x="6" y="200">Dermis</text><text x="6" y="362">Hypodermis</text></g>'
           f'<path d="M97 46H94V106H97M97 110H94V316H97M97 320H94V410H97" fill="none" stroke="{INK}"/>'
           f'<rect x="{L}" y="46" width="320" height="364" fill="none" stroke="{INK}"/>')
# right labels
for y, t, x2, y2 in ((112, "papilla with", 326, 112), (146, "arrector pili", 318, 146), (176, "sebaceous gland", 294, 158), (206, "collagen fibres", 404, 226), (300, "hair follicle", 254, 300), (372, "larger vessels", 402, 368)):
    out.append(f'<text x="436" y="{y + 4}">{t}</text><path d="M432 {y}L{x2} {y2}" stroke="{INK}" stroke-width=".8"/>')
out.append('<text x="436" y="131">capillary loop</text><text x="270" y="24">hair</text><text x="140" y="38" text-anchor="middle">sweat duct</text>'
           '<text x="10" y="284">sweat</text><text x="10" y="299">gland</text>' + f'<path d="M50 284L118 284" stroke="{INK}" stroke-width=".8"/>'
           f'<text x="436" y="342">fat cells</text><path d="M432 338H412" stroke="{INK}" stroke-width=".8"/>')
# inset
out.append('<text x="604" y="24" text-anchor="middle" font-weight="bold">Epidermis enlarged</text>')
X = 552
for y in (46, 53, 60, 67):
    out.append(f'<path d="M{X + (y % 2) * 8} {y}h42m6 0h36" stroke="{OCHRE}" stroke-width="4"/>')
g = [f'<g fill="{LIVE}" stroke="{INK}">']
n = [f'<g fill="{BLUE}">']
for y in (76, 90):
    for k in range(3):
        g.append(f'<rect x="{X + 30 * k}" y="{y}" width="30" height="14" rx="5"/>')
        n.append(f'<ellipse cx="{X + 15 + 30 * k}" cy="{y + 7}" rx="6" ry="2"/>' + "".join(f'<circle cx="{X + d + 30 * k}" cy="{y + e}" r="1.5" fill="{INK}"/>' for d, e in ((5, 5), (7, 10), (24, 4), (25, 10))))
for y in (104, 126, 148):
    for k in range(4):
        g.append(f'<rect x="{X + 22 * k + 1}" y="{y}" width="22" height="22" rx="6"/>')
        n.append(f'<circle cx="{X + 22 * k + 12}" cy="{y + 11}" r="5"/>')
for k in range(6):
    g.append(f'<rect x="{X + 15 * k}" y="170" width="15" height="28" rx="3"/>')
    n.append(f'<ellipse cx="{X + 15 * k + 7}" cy="184" rx="4" ry="7"/>')
out += g + ["</g>"] + n + ["</g>"]
out.append(f'<path d="M{X} 200h90" stroke="{RED}" stroke-width="4"/><path d="M{X + 100} 194V48" stroke="{INK}" stroke-width="1.5" marker-end="url(#a)"/>'
           f'<g font-size="11"><text x="540" y="222">Layers, outside in:</text><text x="540" y="238">corneum (dead)</text><text x="540" y="253">granulosum (grains)</text>'
           f'<text x="540" y="268">spinosum</text><text x="540" y="283">basale (dividing)</text>'
           f'<text x="540" y="306">red line: basement</text><text x="540" y="321">membrane</text><text x="540" y="344">arrow: cells move out</text></g>')
out.append(f'<g font-size="11"><path d="M100 428h22" stroke="{RED}" stroke-width="2"/><text x="128" y="432">arterial side</text>'
           f'<path d="M220 428h22" stroke="{BLUE}" stroke-width="2" stroke-dasharray="5 3"/><text x="248" y="432">venous side</text></g></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
