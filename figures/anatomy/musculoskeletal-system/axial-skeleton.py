"""Axial skeleton: the vertebral column with its curves, a typical vertebra and the thoracic cage.

Left: column from the left side, front on the left, 24 free vertebrae drawn along a computed curve.
Top right: thoracic vertebra from above. Bottom right: cage from the front, ribs sorted by how they
reach the sternum. Schematic.
Used by content/anatomy/musculoskeletal-system/axial-skeleton.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/anatomy/musculoskeletal-system/axial-skeleton.py
"""
from math import atan2, degrees, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 500
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
B, S = ' font-weight="bold"', ' font-size="11"'


def text(x, y, s, anchor="middle", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, col, w=1.5, fill="none", op=1, extra=""):
    out.append(f'<path d="{d}" fill="{fill}" fill-opacity="{op}" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"{extra}/>')


# ---- column: (name, number, top, bottom, depth of the curve: minus = convex forward)
REG = [("cervical", 7, 46, 112, -8, BLUE), ("thoracic", 12, 112, 282, 22, OCHRE), ("lumbar", 5, 282, 384, -14, GREEN)]
text(110, 20, "Column from the side", extra=B)
text(34, 40, "front", "start", ' font-style="italic"')


def xy(y):
    for _, _, a, b, d, _ in REG:
        if y <= b:
            return 104 + d * sin(pi * (y - a) / (b - a))
    return 104


k = 0
for name, n, a, b, d, col in REG:
    step, spines, g = (b - a) / n, "", []
    for i in range(n):
        y = a + (i + .5) * step
        x, ang = xy(y), degrees(atan2(xy(y + 2) - xy(y - 2), 4))
        w, h = 15 + k * .75, step * .74
        g.append(f'<rect x="{-w / 2:.0f}" y="{-h / 2:.0f}" width="{w:.0f}" height="{h:.0f}" rx="2" '
                 f'transform="translate({x:.0f} {y:.0f})rotate({-ang:.0f})"/>')
        spines += f"M{x + w / 2 - 1:.0f} {y:.0f}L{x + w * .7 + 12:.0f} {y + h * (1.3 if name == 'thoracic' else .3):.0f}"
        k += 1
    path(spines, col, 4)
    out.append(f'<g fill="{col}" fill-opacity=".6" stroke="{INK}" stroke-width=".8">{"".join(g)}</g>')
path("M88 386L120 388C142 410 148 434 134 456L122 452C122 430 108 408 88 400Z", INK, 1, RED, .45)
path("M133 459C130 472 122 480 114 484L112 476C118 470 122 464 123 455Z", INK, 1, INK, .35)
for y, s, t, col in [(76, "cervical C1–C7", "curves forward", BLUE), (194, "thoracic T1–T12", "curves backward", OCHRE),
                     (330, "lumbar L1–L5", "curves forward", GREEN), (424, "sacrum", "5 fused", RED), (470, "coccyx", "usually 4, fused", INK)]:
    text(176, y, s, "start", f' fill="{col}"' + B)
    text(176, y + 15, t, "start", S)

path("M312 14V490", INK, .6)
# ---- vertebra from above
text(500, 20, "Thoracic vertebra from above", extra=B)
path("M458 66C458 40 542 40 542 66C542 88 528 98 514 98H486C472 98 458 88 458 66Z", INK, 1.5, OCHRE, .4)
path("M484 96L478 122L434 140L438 152L486 142L494 146L497 190H503L506 146L514 142L562 152L566 140L522 122L516 96L510 98"
     "C522 128 512 136 500 136C488 136 478 128 490 98Z", INK, 1.5, BLUE, .3)
for x in (466, 534):
    out.append(f'<ellipse cx="{x}" cy="90" rx="7" ry="4" fill="{RED}"/>')
text(500, 72, "body")
for x1, y1, x2, y2, tx, ty, s, anc in [(500, 118, 564, 118, 568, 122, "vertebral foramen", "start"), (534, 90, 564, 90, 568, 94, "rib facet", "start"),
                                       (480, 112, 420, 104, 416, 108, "pedicle", "end"), (488, 138, 440, 172, 436, 176, "lamina", "end"),
                                       (436, 146, 408, 146, 404, 150, "transverse", "end"), (501, 180, 560, 180, 564, 184, "spinous process", "start")]:
    path(f"M{x1} {y1}L{x2} {y2}", INK, .8)
    text(tx, ty, s, anc, S)
text(404, 163, "process", "end", S)

# ---- cage from the front
text(500, 226, "Thoracic cage from the front", extra=B)
CX, Y0 = 426, 246
wid = [36, 52, 63, 72, 78, 83, 87, 89, 88, 83, 72, 52]
end = [18, 22, 26, 30, 35, 41, 49, 57, 65, 72, 66, 48]
drop = [16, 26, 35, 43, 50, 57, 63, 66, 66, 62, 34, 22]
out.append(f'<rect x="{CX - 6}" y="{Y0 - 6}" width="12" height="236" fill="{INK}" fill-opacity=".15"/>')
sy = [Y0 + 12 + 17 * i for i in range(7)]
back, front, cart = {}, {}, ""
for i in range(12):
    y, col = Y0 + 15 * i, [RED, OCHRE, GREEN][(i > 6) + (i > 9)]
    m = y + drop[i] // 2
    for s in (-1, 1):
        ex, ey, ox = CX + s * end[i], y + drop[i], CX + s * wid[i]
        back[col] = back.get(col, "") + f"M{CX + 6 * s} {y}C{CX + s * wid[i] // 2} {y - 8} {ox} {y - 2} {ox} {m}"
        front[col] = front.get(col, "") + (f"M{ox} {m}C{ox} {ey - 2} {ex + 10 * s} {ey} {ex} {ey}" if i < 10
                                           else f"M{ox} {m}L{ox - s} {m + 9}")
        if i < 10:
            cart += f"M{ex} {ey}L" + (f"{CX + 9 * s} {sy[i]}" if i < 7 else f"{CX + s * (end[i - 1] - 6)} {ey - 18}")
for col in back:
    path(back[col], col, 1.5)
    path(front[col], col, 4)
path(cart, BLUE, 3, extra=' stroke-dasharray="4 2"')
path(f"M{CX - 13} {Y0 + 2}H{CX + 13}L{CX + 9} {Y0 + 28}H{CX - 9}Z", INK, 1, "#e9e2d6")
path(f"M{CX - 9} {Y0 + 30}H{CX + 9}V{Y0 + 118}H{CX - 9}ZM{CX - 4} {Y0 + 120}H{CX + 4}L{CX} {Y0 + 138}Z", INK, 1, "#e9e2d6")
for y, s, t, col in [(270, "true ribs 1–7", "own cartilage to sternum", RED), (326, "false ribs 8–10", "cartilage joins the one above", OCHRE),
                     (382, "floating ribs 11–12", "free front end", GREEN)]:
    text(532, y, s, "start", f' fill="{col}"' + B)
    text(532, y + 15, t if len(t) < 20 else t[:t.rfind(" ", 0, 20)], "start", S)
    if len(t) >= 20:
        text(532, y + 29, t[t.rfind(" ", 0, 20) + 1:], "start", S)
text(532, 440, "dashed: cartilage", "start", f' fill="{BLUE}"' + S)
text(500, 494, "sternum in the middle; column behind", extra=S)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
