"""The four basic tissue types as simplified drawings, with how much extracellular matrix each has.

Panels, left to right: epithelium (a sheet of packed cells with a free apical surface, resting
on a basement membrane), connective tissue (scattered fibroblasts among collagen and elastic
fibres in ground substance), muscle tissue (skeletal fibres with many nuclei and striations,
branched cardiac cells joined at intercalated discs, spindle-shaped smooth muscle cells) and
nervous tissue (a neuron with dendrites and an axon, and small glial cells). Schematic, not to
scale (Wikipedia, CC BY-SA 4.0: "Tissue (biology)", "Epithelium", "Connective tissue",
"Muscle tissue", "Nervous tissue").
Used by content/anatomy/tissues/tissue-types.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/anatomy/tissues/four-tissue-types.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 760, 300
PW, TOP, BOT = 170, 40, 230   # panel width, top and bottom of each drawing box
X0 = [20, 205, 390, 575]      # left edge of each panel

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round" stroke-linecap="round">']
TITLES = ["Epithelial", "Connective", "Muscle", "Nervous"]
MATRIX = ["little matrix", "matrix dominates", "little matrix", "little matrix"]
for x, t, m in zip(X0, TITLES, MATRIX):
    out.append(f'<rect x="{x}" y="{TOP}" width="{PW}" height="{BOT - TOP}" fill="none" stroke="{INK}" '
               f'stroke-width="0.8" stroke-dasharray="3 3"/>')
    out.append(f'<text x="{x + PW // 2}" y="{TOP - 12}" text-anchor="middle" font-weight="bold" '
               f'font-size="13">{t}</text>')
    out.append(f'<text x="{x + PW // 2}" y="{BOT + 18}" text-anchor="middle" font-style="italic">{m}</text>')

# --- Epithelium: a row of columnar cells on a basement membrane, connective tissue below ---
x = X0[0]
for i in range(7):
    cx = x + 15 + 20 * i
    out.append(f'<rect x="{cx}" y="70" width="20" height="62" fill="none" stroke="{RED}" stroke-width="1.6"/>')
    out.append(f'<ellipse cx="{cx + 10}" cy="112" rx="5" ry="7" fill="{RED}"/>')
out.append(f'<path d="M{x + 10} 136H{x + 160}" stroke="{OCHRE}" stroke-width="3"/>')
for k in range(5):  # loose fibres underneath
    y = 160 + 13 * k
    out.append(f'<path d="M{x + 12} {y}q35 -8 70 0t70 0" fill="none" stroke="{OCHRE}" stroke-width="1"/>')
out.append(f'<text x="{x + 85}" y="62" text-anchor="middle" font-size="11">free (apical) surface</text>')
out.append(f'<text x="{x + 85}" y="152" text-anchor="middle" font-size="11">basement membrane</text>')

# --- Connective tissue: fibres in ground substance, scattered fibroblasts ---
x = X0[1]
out.append(f'<rect x="{x + 1}" y="{TOP + 1}" width="{PW - 2}" height="{BOT - TOP - 2}" fill="{OCHRE}" '
           f'fill-opacity="0.12"/>')
for k in range(7):  # thick wavy collagen bundles
    y = 58 + 25 * k
    out.append(f'<path d="M{x + 8} {y}q19 -10 38 0t38 0t38 0t38 0" fill="none" stroke="{OCHRE}" '
               f'stroke-width="3.5"/>')
for k in range(4):  # thin elastic fibres
    out.append(f'<path d="M{x + 20 + 40 * k} 50L{x + 50 + 30 * k} 222" stroke="{INK}" stroke-width="1"/>')
for fx, fy in [(40, 82), (110, 120), (60, 170), (135, 205), (130, 60)]:
    out.append(f'<ellipse cx="{x + fx}" cy="{fy}" rx="11" ry="4" fill="{BLUE}"/>')

# --- Muscle: skeletal, cardiac, smooth (top to bottom) ---
x = X0[2]
out.append(f'<rect x="{x + 10}" y="52" width="150" height="34" rx="6" fill="none" stroke="{RED}" '
           f'stroke-width="1.6"/>')
out.append(f'<path d="' + "".join(f"M{x + 16 + 6 * k} 54v30" for k in range(24)) +
           f'" stroke="{RED}" stroke-width="1"/>')
for nx in (30, 80, 130):
    out.append(f'<ellipse cx="{x + nx}" cy="69" rx="7" ry="3" fill="{INK}"/>')
out.append(f'<text x="{x + 85}" y="100" text-anchor="middle" font-size="11">skeletal</text>')
# cardiac: two cells joined end to end at an intercalated disc, the right one branching
out.append(f'<path d="M{x + 12} 110h78v28h-78z" fill="none" stroke="{RED}" stroke-width="1.6"/>')
out.append(f'<path d="M{x + 90} 110h68v28h-30l-14 14h-12l12 -14h-24" fill="none" stroke="{RED}" '
           f'stroke-width="1.6"/>')
out.append(f'<path d="M{x + 90} 110l3 4l-3 4l3 4l-3 4l3 4l-3 4l3 4" fill="none" stroke="{INK}" '
           f'stroke-width="2.5"/>')
out.append(f'<path d="' + "".join(f"M{x + 18 + 6 * k} 112v24" for k in range(12)) +
           "".join(f"M{x + 100 + 6 * k} 112v24" for k in range(10)) + f'" stroke="{RED}" stroke-width="0.8"/>')
out.append(f'<ellipse cx="{x + 50}" cy="124" rx="6" ry="3" fill="{INK}"/>')
out.append(f'<ellipse cx="{x + 125}" cy="120" rx="6" ry="3" fill="{INK}"/>')
out.append(f'<text x="{x + 85}" y="164" text-anchor="middle" font-size="11">cardiac (disc in black)</text>')
# smooth: spindles
for k, (sx, sy) in enumerate([(14, 182), (70, 178), (40, 198), (100, 196), (118, 180)]):
    out.append(f'<path d="M{x + sx} {sy}q22 -8 44 0q-22 8 -44 0z" fill="none" stroke="{RED}" '
               f'stroke-width="1.6"/>')
    out.append(f'<ellipse cx="{x + sx + 22}" cy="{sy}" rx="5" ry="2" fill="{INK}"/>')
out.append(f'<text x="{x + 85}" y="222" text-anchor="middle" font-size="11">smooth</text>')

# --- Nervous tissue: neuron with dendrites and axon, glial cells ---
x = X0[3]
cx, cy = x + 50, 110
out.append(f'<circle cx="{cx}" cy="{cy}" r="14" fill="none" stroke="{BLUE}" stroke-width="2"/>')
out.append(f'<circle cx="{cx}" cy="{cy}" r="5" fill="{BLUE}"/>')
for ang in (110, 160, 210, 250, 60):
    a = ang * pi / 180
    x1, y1 = cx + 14 * cos(a), cy - 14 * sin(a)
    x2, y2 = cx + 38 * cos(a), cy - 38 * sin(a)
    fork = "".join(f"M{x2:.0f} {y2:.0f}l{12 * cos(a + d):.0f} {-12 * sin(a + d):.0f}" for d in (-0.6, 0.6))
    out.append(f'<path d="M{x1:.0f} {y1:.0f}L{x2:.0f} {y2:.0f}{fork}" fill="none" stroke="{BLUE}" '
               f'stroke-width="1.6"/>')
out.append(f'<path d="M{cx + 14} {cy + 4}C{cx + 50} {cy + 20} {cx + 60} {cy + 60} {cx + 105} {cy + 70}" '
           f'fill="none" stroke="{BLUE}" stroke-width="2"/>')
out.append(f'<path d="M{cx + 105} {cy + 70}l6 -8M{cx + 105} {cy + 70}l8 4M{cx + 105} {cy + 70}l2 10" '
           f'stroke="{BLUE}" stroke-width="1.6"/>')
for gx, gy in [(120, 70), (140, 110), (25, 190), (75, 205)]:
    out.append(f'<circle cx="{x + gx}" cy="{gy}" r="6" fill="{GREEN}"/>')
    out.append(f'<path d="M{x + gx - 12} {gy}h24M{x + gx} {gy - 12}v24" stroke="{GREEN}" stroke-width="1"/>')
out.append(f'<text x="{cx + 24}" y="54" text-anchor="middle" font-size="11">dendrites</text>')
out.append(f'<text x="{x + 122}" y="202" font-size="11">axon</text>')
out.append(f'<text x="{x + 132}" y="134" font-size="11" fill="{GREEN}">glia</text>')

# Legend line
out.append(f'<text x="{W // 2}" y="{H - 30}" text-anchor="middle">'
           f'Cells: nuclei filled. Extracellular matrix: fibres (ochre lines) and ground substance '
           f'(shaded).</text>')
out.append(f'<text x="{W // 2}" y="{H - 12}" text-anchor="middle" font-style="italic">'
           f'Schematic drawings, not to scale.</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
