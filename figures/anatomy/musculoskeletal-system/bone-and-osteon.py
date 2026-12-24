"""A long bone cut lengthwise, and one osteon of its compact bone cut across.

Schematic, not to scale: the osteon is about a fifth to a quarter of a millimetre wide in life.
Used by content/anatomy/musculoskeletal-system/bone-and-cartilage-structure.md.
Run: python figures/anatomy/musculoskeletal-system/bone-and-osteon.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
BONE, SPONGE, MARROW, CART = "#e6d3a8", "#f8efd9", "#f3d9d0", "#a9c3d6"
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 430" width="680" height="430" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       '<g font-weight="bold" text-anchor="middle"><text x="100" y="18">Long bone, cut lengthwise</text><text x="500" y="18">One osteon, cut across</text></g>']
# outer outline of the bone, symmetrical about x = 100 and y = 218
outer = "M40 80q0 -40 60 -40q60 0 60 40q0 34 -26 66V290q26 32 26 66q0 40 -60 40q-60 0 -60 -40q0 -34 26 -66V146Q40 114 40 80z"
out.append(f'<path d="{outer}" fill="{BONE}" stroke="{INK}" stroke-width="1.5"/>')
for s, ty in ((1, 0), (-1, 436)):
    out.append(f'<g transform="matrix(1 0 0 {s} 0 {ty})"><path d="M46 80q0 -33 54 -33q54 0 54 33q0 28 -26 58L120 156H80L72 138Q46 108 46 80z" fill="{SPONGE}"/>'
               f'<path d="M50 70L82 100L56 104L88 134L76 144M66 54L98 82L82 100L112 124L88 134L104 152M100 48L98 82L130 104L112 124L124 142M134 55L98 82M134 55L130 104L148 98M50 84L82 100M148 72L112 84" fill="none" stroke="{OCHRE}" stroke-width="3"/>'
               f'<path d="M36 82q-2 -48 64 -48q66 0 64 48l-8 0q2 -38 -56 -38q-58 0 -56 38z" fill="{CART}" stroke="{BLUE}"/></g>')
out.append(f'<rect x="80" y="154" width="40" height="128" rx="14" fill="{MARROW}" stroke="{INK}" stroke-width=".8"/>'
           f'<path d="M38 90Q42 118 62 147V289Q42 318 38 346M162 90Q158 118 138 147V289Q158 318 162 346" fill="none" stroke="{RED}" stroke-width="2.5"/>')
for y, a, b, x2, y2 in ((44, "articular", "cartilage", 148, 46), (96, "spongy bone", "(trabeculae)", 132, 96), (176, "periosteum", "", 140, 176), (216, "compact bone", "", 129, 216), (252, "medullary cavity", "(marrow)", 108, 252)):
    out.append(f'<text x="196" y="{y + 4}">{a}</text><text x="196" y="{y + 19}">{b}</text><path d="M192 {y}L{x2} {y2}" stroke="{INK}" stroke-width=".8"/>')
out.append('<text x="196" y="340">end (epiphysis)</text><text x="196" y="300">shaft (diaphysis)</text>' + f'<path d="M192 336H152M192 296L140 284" stroke="{INK}" stroke-width=".8"/>')

# osteon
cx, cy = 500, 200
radii = (150, 125, 100, 75, 50)
out.append(f'<g fill="{BONE}" stroke="{OCHRE}" stroke-width="1.5">' + "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}"/>' for r in radii) + "</g>")


def pt(r, a):
    return f"{round(cx + r * math.cos(math.radians(a)))} {round(cy + r * math.sin(math.radians(a)))}"


rings = [(50, 8), (75, 8), (100, 16), (125, 16)]
can = []
for i, (r, n) in enumerate(rings):
    inner = 27 if i == 0 else rings[i - 1][0]
    for k in range(n):
        a = 360 / n * k + (11 if n == 8 else 0)
        if i == 0:
            can += [f"M{pt(27, a - 9)}L{pt(r, a)}", f"M{pt(27, a + 9)}L{pt(r, a)}"]
        else:
            m = rings[i - 1][1]
            near = [360 / m * j + (11 if m == 8 else 0) for j in range(m)]
            near.sort(key=lambda b: abs((b - a + 180) % 360 - 180))
            can.append(f"M{pt(inner, near[0])}L{pt(r, a)}")
        step = 360 / n
        if n == 16 or i == 1:
            can.append(f"M{pt(r, a)}Q{pt(r + 9, a + step / 2)} {pt(r, a + step)}")
out.append(f'<path d="{"".join(can)}" fill="none" stroke="{INK}" stroke-width=".8"/>')
for r, n in rings:
    for k in range(n):
        a = 360 / n * k + (11 if n == 8 else 0)
        x, y = pt(r, a).split()
        out.append(f'<ellipse cx="{x}" cy="{y}" rx="4" ry="9" transform="rotate({round(a)} {x} {y})"/>')
out.append(f'<circle cx="{cx}" cy="{cy}" r="27" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
           f'<circle cx="{cx - 9}" cy="{cy}" r="8" fill="{RED}"/><circle cx="{cx + 11}" cy="{cy}" r="10" fill="{BLUE}"/>')
out.append(f'<g stroke="{INK}" stroke-width=".8"><path d="M392 372L494 208M480 372L511 210"/><path d="M340 52L398 112"/><path d="M616 46L590 102"/><path d="M618 372L580 280"/></g>')
out.append('<text x="368" y="386">artery</text><text x="462" y="386">vein</text><text x="312" y="46">lamella</text><text x="556" y="40">lacuna (bone cell)</text><text x="582" y="386">canaliculus</text>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n</svg>\n", encoding="utf-8")
