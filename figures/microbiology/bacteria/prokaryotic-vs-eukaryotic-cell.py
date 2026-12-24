"""Schematic of a prokaryotic (bacterial) cell beside a eukaryotic (animal) cell, with a to-scale strip.

Top: the two cell plans, NOT to scale, with their main parts labelled. Bottom: the same two
cells drawn to one scale, an E. coli rod about 2 um long and 0.7 um wide beside a hepatocyte
drawn as a cube with 20 um sides (Wikipedia, CC BY-SA 4.0: "Escherichia coli", "Hepatocyte").
Used by content/microbiology/bacteria/prokaryotic-and-eukaryotic-cells.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/microbiology/bacteria/prokaryotic-vs-eukaryotic-cell.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 760, 480
PX_PER_UM = 6  # bottom strip: pixels per micrometre

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round" stroke-linecap="round">']


def label(x, y, text, x2, y2, anchor="start"):
    """Text at (x, y) with a thin leader line to the point (x2, y2)."""
    out.append(f'<path d="M{x} {y - 4}L{x2} {y2}" stroke="{INK}" stroke-width="0.8" fill="none"/>')
    dx = -6 if anchor == "end" else 6
    out.append(f'<text x="{x + dx}" y="{y}" text-anchor="{anchor}">{text}</text>')


def ribosomes(points, color):
    return "".join(f'<circle cx="{x}" cy="{y}" r="2" fill="{color}"/>' for x, y in points)


# Panel titles
out.append('<g font-size="13" font-weight="bold" text-anchor="middle">'
           '<text x="150" y="20">Prokaryotic cell (bacterium)</text>'
           '<text x="490" y="20">Eukaryotic cell (animal)</text></g>')

# --- Prokaryote: rod with wall (outer) and membrane (inner) ---
out.append(f'<rect x="60" y="80" width="190" height="90" rx="45" fill="none" stroke="{OCHRE}" stroke-width="5"/>')
out.append(f'<rect x="67" y="87" width="176" height="76" rx="38" fill="none" stroke="{BLUE}" stroke-width="2"/>')
# nucleoid: a tangled loop in the middle (no envelope)
pts = []
for i in range(73):
    t = 2 * pi * i / 72
    r = 22 + 7 * sin(5 * t)
    pts.append(f"{155 + 1.6 * r * cos(t):.0f},{125 + 0.8 * r * sin(t):.0f}")
out.append(f'<polygon points="{" ".join(pts)}" fill="none" stroke="{RED}" stroke-width="1.6"/>')
# plasmid
out.append(f'<circle cx="214" cy="110" r="8" fill="none" stroke="{RED}" stroke-width="1.6" stroke-dasharray="3 2"/>')
out.append(ribosomes([(92, 108), (100, 140), (112, 120), (205, 145), (220, 132), (190, 100), (120, 98)], GREEN))
# flagellum
wave = " ".join(f"{250 + i * 3},{125 + round(7 * sin(i * 0.7))}" for i in range(18))
out.append(f'<polyline points="{wave}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
label(40, 60, "cell wall", 78, 88)
label(250, 60, "plasma membrane", 232, 90, "end")
label(30, 205, "nucleoid (no envelope)", 140, 140)
label(215, 205, "70S ribosomes", 205, 147)
label(270, 92, "plasmid", 220, 106)
label(276, 168, "flagellum", 286, 133)

# --- Eukaryote (drawn 25 px lower, in a shifted group) ---
out.append('<g transform="translate(0 25)">')
out.append(f'<ellipse cx="490" cy="135" rx="150" ry="100" fill="none" stroke="{BLUE}" stroke-width="2"/>')
# nucleus: double membrane with nucleolus
out.append(f'<circle cx="470" cy="135" r="38" fill="none" stroke="{RED}" stroke-width="1.6"/>')
out.append(f'<circle cx="470" cy="135" r="34" fill="none" stroke="{RED}" stroke-width="1.6" stroke-dasharray="6 3"/>')
out.append(f'<circle cx="478" cy="128" r="10" fill="{RED}" fill-opacity="0.35"/>')
# rough ER: curved sheets around the nucleus with ribosomes
er = "".join(f'<path d="M{424 - k * 9} {98 - k * 4}Q{400 - k * 12} {135} {424 - k * 9} {172 + k * 4}"/>'
             for k in range(3))
out.append(f'<g fill="none" stroke="{GREEN}" stroke-width="1.6">{er}</g>')
out.append(ribosomes([(400, 116), (396, 136), (400, 156), (386, 120), (383, 140), (387, 160)], GREEN))
out.append(ribosomes([(540, 205), (470, 215), (430, 200)], GREEN))
# mitochondrion with cristae
out.append(f'<ellipse cx="570" cy="90" rx="34" ry="15" fill="none" stroke="{OCHRE}" stroke-width="1.6"/>')
cr = "".join(f"M{548 + 9 * k} {78 + (k % 2) * 4}v{16 - (k % 2) * 8}" for k in range(5))
out.append(f'<path d="{cr}" stroke="{OCHRE}" stroke-width="1.4" fill="none"/>')
# Golgi: stacked arcs
golgi = "".join(f'<path d="M{548 + 6 * k} {128}Q{585 + 6 * k} {150} {548 + 6 * k} {172}"/>' for k in range(4))
out.append(f'<g fill="none" stroke="{BLUE}" stroke-width="2">{golgi}</g>')
# lysosome
out.append(f'<circle cx="520" cy="200" r="7" fill="none" stroke="{INK}" stroke-width="1.4"/>')
label(370, 225, "plasma membrane", 384, 206, "end")
label(470, 262, "nucleus (double envelope)", 472, 174)
label(330, 22, "rough ER with 80S ribosomes", 410, 100)
label(652, 70, "mitochondrion", 605, 88)
label(652, 150, "Golgi", 598, 150)
label(652, 205, "lysosome", 528, 201)
out.append("</g>")

out.append('<path d="M20 312H740" stroke="#2b2724" stroke-width="0.6" stroke-dasharray="4 4"/>')
out.append('<text x="20" y="300" font-style="italic">Above: not to scale.</text>')
out.append('<text x="20" y="332" font-style="italic">Below: both cells to one scale.</text>')

# --- Bottom strip: to scale ---
y0 = 400
ec_l, ec_w = 2.0 * PX_PER_UM, 0.7 * PX_PER_UM
out.append(f'<rect x="150" y="{y0 - ec_w / 2:.0f}" width="{ec_l:.0f}" height="{ec_w:.0f}" rx="2" fill="{BLUE}"/>')
out.append(f'<text x="172" y="{y0 + 4}"><tspan font-style="italic">E. coli</tspan>, about 2 µm × 0.7 µm</text>')
side = 20 * PX_PER_UM
out.append(f'<rect x="440" y="{y0 - side // 2}" width="{side}" height="{side}" fill="none" stroke="{GREEN}" '
           f'stroke-width="2"/>')
out.append(f'<text x="{450 + side}" y="{y0 - 4}">hepatocyte,</text>'
           f'<text x="{450 + side}" y="{y0 + 12}">20 µm across</text>')
# scale bar 10 um
out.append(f'<path d="M150 {y0 + 40}h{10 * PX_PER_UM}M150 {y0 + 36}v8M{150 + 10 * PX_PER_UM} {y0 + 36}v8" '
           f'stroke="{INK}" stroke-width="1.6"/>')
out.append(f'<text x="{150 + 5 * PX_PER_UM}" y="{y0 + 58}" text-anchor="middle">10 µm</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
