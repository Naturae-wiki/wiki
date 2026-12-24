"""Skeletal, cardiac and smooth muscle seen lengthwise and in cross-section.

Teaching point: shape of the cells, presence of bands, and where the nuclei lie. Not to scale
(a skeletal fibre is far longer and wider than the other two cells).
Used by content/anatomy/tissues/muscle-tissue.md.
Run: python figures/anatomy/tissues/three-muscle-types.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
MEAT = "#f1dcd5"
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 440" width="680" height="440" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       '<g font-weight="bold" text-anchor="middle"><text x="270" y="20">lengthwise</text>'
       '<text x="590" y="20">across</text></g>']


def nuc(x, y, rx, ry):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{BLUE}"/>'


def bands(x0, x1, y0, y1, step=9):
    return "".join(f"M{x} {y0}V{y1}" for x in range(x0, x1, step))


# skeletal: two parallel fibres, nuclei at the edge
for y in (42, 88):
    out.append(f'<rect x="120" y="{y}" width="300" height="40" fill="{MEAT}" stroke="{INK}"/>'
               f'<path d="{bands(126, 420, y, y + 40)}" stroke="{RED}" stroke-width="3" opacity=".55"/>')
    out += [nuc(x, y + 5 if (i % 2) else y + 35, 12, 3) for i, x in enumerate((150, 220, 290, 360))]
# cardiac: branched cells joined at stepped discs
top = 172
out.append(f'<path d="M120 {top}H420V{top + 34}H330L300 {top + 56}H420V{top + 90}H120V{top + 56}H200L230 {top + 34}H120z" '
           f'fill="{MEAT}" stroke="{INK}"/>')
out.append(f'<path d="{bands(126, 232, top, top + 34)}{bands(234, 330, top, top + 34)}{bands(333, 420, top, top + 34)}'
           f'{bands(126, 200, top + 56, top + 90)}{bands(207, 300, top + 56, top + 90)}{bands(306, 420, top + 56, top + 90)}" '
           f'stroke="{RED}" stroke-width="3" opacity=".55"/>')
for x, y in ((190, top), (350, top), (170, top + 56), (342, top + 56)):
    out.append(f'<path d="M{x} {y}v11h8v12h-8v11" fill="none" stroke="{INK}" stroke-width="4"/>')
out.append(f'<path d="{bands(234, 300, top + 34, top + 56)}" stroke="{RED}" stroke-width="3" opacity=".55"/>'
           f'<path d="M215 {top + 46}h34v-7h32v7h34" fill="none" stroke="{INK}" stroke-width="4"/>')
out += [nuc(x, y, 11, 6) for x, y in ((155, top + 17), (270, top + 17), (390, top + 17), (145, top + 73), (250, top + 73), (385, top + 73))]
# smooth: overlapping spindles
for x, y in ((120, 322), (272, 322), (196, 340), (120, 358), (272, 358), (196, 376)):
    out.append(f'<path d="M{x} {y}q74 -22 148 0q-74 22 -148 0z" fill="{MEAT}" stroke="{INK}"/>' + nuc(x + 74, y, 17, 4))

# cross-sections
for cx, cy in ((560, 62), (606, 62), (583, 102), (629, 102), (537, 102)):
    pts = " ".join(f"{round(cx + 23 * math.cos(math.radians(60 * k + 30)))},{round(cy + 23 * math.sin(math.radians(60 * k + 30)))}" for k in range(6))
    out.append(f'<polygon points="{pts}" fill="{MEAT}" stroke="{INK}"/>' + nuc(cx - 6, cy - 17, 5, 3) + nuc(cx + 15, cy + 9, 3, 5))
for cx, cy, n in ((550, 192, 1), (592, 188, 1), (630, 198, 0), (566, 232, 0), (608, 234, 1)):
    out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="20" ry="18" fill="{MEAT}" stroke="{INK}"/>' + (nuc(cx, cy, 6, 6) if n else ""))
for cx, cy, r in ((548, 326, 13), (578, 322, 6), (602, 330, 14), (630, 324, 8), (562, 352, 7), (584, 354, 14), (614, 358, 6),
                  (546, 376, 11), (606, 380, 13), (632, 368, 9), (572, 382, 6)):
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{MEAT}" stroke="{INK}"/>' + (nuc(cx, cy, 5, 5) if r > 11 else ""))
# labels
for y, t, a, b in ((82, "Skeletal", "striated,", "many nuclei"), (210, "Cardiac", "striated,", "branched"), (342, "Smooth", "no bands,", "spindles")):
    out.append(f'<text x="14" y="{y}" font-weight="bold" font-size="14">{t}</text><text x="14" y="{y + 18}">{a}</text><text x="14" y="{y + 34}">{b}</text>')
out.append('<g font-size="11"><text x="120" y="146">nuclei at the edge of long parallel fibres</text>'
           '<text x="590" y="146" text-anchor="middle">nuclei at the rim</text>'
           f'<text x="120" y="{top + 108}">one central nucleus; stepped dark lines: intercalated discs</text>'
           f'<text x="590" y="{top + 108}" text-anchor="middle">nucleus central</text>'
           '<text x="120" y="412">one central nucleus; ends overlap the middles of neighbours</text>'
           '<text x="590" y="412" text-anchor="middle">unequal profiles, few nuclei</text></g>')
out.append(f'<path d="M14 158H666M14 292H666" stroke="{INK}" opacity=".3"/>'
           f'<ellipse cx="24" cy="430" rx="8" ry="4" fill="{BLUE}"/><text x="38" y="434" font-size="11">nucleus</text></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
