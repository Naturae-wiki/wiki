"""Layers of the wall of the small intestine, and what shortening of the circular muscle does.

Left: longitudinal section, lumen at the top, so that the circular fibres are cut across (dots)
and the longitudinal fibres run along the section. Not to scale. Right: the ring model of the
worked example, drawn to scale: an incompressible wall whose cross-section keeps its area while
the outer radius falls from 13 mm to 9 mm.
Used by content/anatomy/digestive-system/gut-wall-layers.md.
Run: python figures/anatomy/digestive-system/gut-wall.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def add(s):
    out.append(s)


def text(x, y, s, anchor="start", size=12, extra=""):
    add(f'<text x="{round(x)}" y="{round(y)}" text-anchor="{anchor}" font-size="{size}"{extra}>{s}</text>')


def line(d, col=INK, w=1.2, extra=""):
    add(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}"{extra}/>')


def shape(d, fill, op=0.2, stroke=INK, w=1.4):
    add(f'<path d="{d}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{w}"/>')


def save():
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}" '
            f'stroke-linejoin="round" stroke-linecap="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n")


BOLD = ' font-weight="bold"'
from math import pi, sqrt
W, H = 760, 420
text(10, 18, "Wall of the small intestine (longitudinal section)", size=13, extra=BOLD)
L, R = 14, 300
# lamina propria and epithelium: villi and crypts
prof = f"M{L} 118"
for k in range(4):
    x = L + 12 + 70 * k
    prof += f"H{x}V60Q{x + 14} 34 {x + 28} 60V118H{x + 38}V142Q{x + 43} 150 {x + 48} 142V118"
prof += f"H{R}"
shape(prof + f"V160H{L}Z", OCHRE, 0.25, "none")
line(prof, RED, 3.5)
for k in range(4):
    line(f"M{L + 26 + 70 * k} 62V150", GREEN, 2)
add(f'<rect x="{L}" y="160" width="{R - L}" height="8" fill="{RED}" fill-opacity="0.6" stroke="{INK}" stroke-width="0.8"/>')
add(f'<rect x="{L}" y="168" width="{R - L}" height="62" fill="{OCHRE}" fill-opacity="0.12" stroke="{INK}" stroke-width="0.8"/>')
for k in range(3):
    line(f"M{L + 8} {182 + 17 * k}q34 -8 68 0t68 0t68 0t62 0", OCHRE, 1.2)
for x, c in ((60, RED), (84, BLUE), (210, RED), (234, BLUE)):
    add(f'<circle cx="{x}" cy="196" r="8" fill="#fff" stroke="{c}" stroke-width="2.4"/>')


def plexus(y, xs):
    line(f"M{L} {y}H{R}", INK, 1.2)
    for x in xs:
        add(f'<ellipse cx="{x}" cy="{y}" rx="12" ry="5" fill="{INK}"/>')


plexus(222, (120, 270))
add(f'<rect x="{L}" y="230" width="{R - L}" height="54" fill="{RED}" fill-opacity="0.2" stroke="{INK}" stroke-width="0.8"/>')
line(f"M{L + 10} 240H{R - 4}M{L + 16} 251H{R - 4}M{L + 10} 262H{R - 4}M{L + 16} 273H{R - 4}", RED, 5, ' stroke-dasharray="0.1 13"')
add(f'<rect x="{L}" y="284" width="{R - L}" height="14" fill="#fff" stroke="{INK}" stroke-width="0.8"/>')
plexus(291, (60, 150, 240))
add(f'<rect x="{L}" y="298" width="{R - L}" height="36" fill="{RED}" fill-opacity="0.2" stroke="{INK}" stroke-width="0.8"/>')
for k in range(4):
    line(f"M{L + 6} {304 + 8 * k}H{R - 6}", RED, 2, ' stroke-dasharray="46 5"')
add(f'<rect x="{L}" y="334" width="{R - L}" height="12" fill="{OCHRE}" fill-opacity="0.25" stroke="{INK}" stroke-width="0.8"/>')
line(f"M{L} 348H{R}", BLUE, 4)
text(157, 34, "lumen", "middle", 12, ' font-style="italic"')
text(157, 368, "peritoneal cavity", "middle", 12, ' font-style="italic"')
for y, s, tx, ty in ((70, "epithelium (villi, crypts)", 266, 72), (112, "lamina propria, lacteal", 228, 112),
                     (164, "muscularis mucosae", 300, 164), (192, "submucosa, vessels", 300, 192),
                     (222, "submucosal plexus", 300, 222), (256, "circular muscle", 300, 256),
                     (291, "myenteric plexus", 300, 291), (316, "longitudinal muscle", 300, 316),
                     (347, "serosa (mesothelium)", 300, 347)):
    text(332, y + 4, s)
    line(f"M328 {y}L{tx} {ty}", INK, 1)
for y0, y1, s in ((44, 168, "mucosa"), (232, 334, "muscularis")):
    line(f"M508 {y0}H514V{y1}H508", INK, 1.4)
    add(f'<text transform="translate(528 {(y0 + y1) // 2}) rotate(-90)" text-anchor="middle" font-size="12"{BOLD}>{s}</text>')

# --- ring model to scale ---
S = 5.2                                     # px per mm
ri, ro, ro2 = 10.0, 13.0, 9.0               # mm
area = pi * (ro ** 2 - ri ** 2)
ri2 = sqrt(ro2 ** 2 - area / pi)
text(560, 18, "Same wall, two states", size=13, extra=BOLD)
for cy, a, b, name in ((120, ro, ri, "relaxed"), (300, ro2, ri2, "circular muscle short")):
    add(f'<circle cx="652" cy="{cy}" r="{a * S:.0f}" fill="{RED}" fill-opacity="0.3" stroke="{RED}" stroke-width="2"/>')
    add(f'<circle cx="652" cy="{cy}" r="{b * S:.0f}" fill="#fff" stroke="{INK}" stroke-width="1.4"/>')
    text(652, cy - a * S - 12, name, "middle", 12)
text(652, 208, f"outer {ro:.0f} mm, lumen {ri:.0f} mm", "middle", 11)
text(652, 366, f"outer {ro2:.0f} mm, lumen {ri2:.1f} mm", "middle", 11)
text(652, 382, f"(radii); wall area {area:.0f} mm² in both", "middle", 11)
text(652, 404, f"outer −{100 * (1 - ro2 / ro):.0f}%, lumen −{100 * (1 - ri2 / ri):.0f}%", "middle", 12, BOLD)
save()
