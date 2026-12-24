"""Parts of a generalised bacterial cell, and the ways flagella are arranged.

Top: schematic rod, NOT to scale. Parts found in every bacterium have a bold label, parts found
only in some have a plain label marked "some". Bottom: five flagellar arrangements.
Used by content/microbiology/bacteria/bacterial-cell-structure.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/microbiology/bacteria/bacterial-cell-parts.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 700, 470
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round" stroke-linecap="round">']


def path(d, color, w=1.6, extra=""):
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}"{extra}/>')


def label(x, y, text, x2, y2, anchor="middle", core=False, dy=4):
    """Text at (x, y) and a leader from beside it to (x2, y2)."""
    weight = ' font-weight="bold"' if core else ""
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{weight}>{text}</text>')
    x1 = {"middle": x, "start": x - 5, "end": x + 5}[anchor]
    y1 = y + dy if anchor == "middle" else y - 4
    path(f"M{x1} {y1}L{x2} {y2}", INK, 0.8)


def wave(x, y, dx, dy, n, amp):
    """Wavy line of n steps from (x, y) along (dx, dy) per step."""
    ln = (dx * dx + dy * dy) ** 0.5
    pts = [f"{x + dx * i / 2 - dy / ln * amp * sin(i * 0.52):.0f} {y + dy * i / 2 + dx / ln * amp * sin(i * 0.52):.0f}"
           for i in range(2 * n - 1)]
    return "M" + "L".join(pts)


# fimbriae: many short hairs; one long pilus
hairs = "".join(f"M{x} 124v-16M{x} 256v16" for x in range(210, 470, 20) if x not in (290, 310))
path(hairs, GREEN, 1.4)
path("M191 160Q150 130 118 142", GREEN, 2.6)
# capsule, wall, membrane
out.append(f'<rect x="150" y="112" width="380" height="156" rx="78" fill="none" stroke="{INK}" stroke-width="1.2" stroke-dasharray="3 4"/>')
out.append(f'<rect x="168" y="128" width="344" height="124" rx="62" fill="#fff" stroke="{OCHRE}" stroke-width="7"/>')
out.append(f'<rect x="177" y="137" width="326" height="106" rx="53" fill="none" stroke="{BLUE}" stroke-width="2.4"/>')
# nucleoid
pts = []
for i in range(90):
    t = 2 * pi * i / 90
    r = 1 + 0.32 * sin(7 * t)
    pts.append(f"{315 + 72 * r * cos(t):.0f},{190 + 25 * r * sin(t):.0f}")
out.append(f'<polygon points="{" ".join(pts)}" fill="none" stroke="{RED}" stroke-width="1.6"/>')
out.append(f'<circle cx="440" cy="168" r="11" fill="none" stroke="{RED}" stroke-width="1.6" stroke-dasharray="3 2"/>')
dots = [(205, 178), (208, 212), (225, 160), (260, 156), (275, 230), (330, 232), (365, 154),
        (385, 228), (425, 200), (440, 222), (460, 196), (478, 178), (405, 160), (196, 192), (310, 151)]
out.append("".join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{GREEN}"/>' for x, y in dots))
out.append(f'<circle cx="238" cy="222" r="8" fill="{OCHRE}" fill-opacity="0.5" stroke="{OCHRE}"/>')
# flagellum with basal body
path(wave(512, 190, 6, 0, 22, 9), INK, 2.2)
out.append(f'<rect x="498" y="182" width="14" height="16" fill="{INK}"/>')

label(230, 60, "cell wall (nearly all)", 262, 126, core=True)
label(400, 60, "cytoplasmic membrane", 372, 136, core=True)
label(90, 84, "capsule (some)", 176, 135)
label(560, 84, "plasmid (some)", 449, 160)
out.append('<text x="112" y="146" text-anchor="end">pilus (some)</text>')
label(600, 152, "flagellum (some)", 580, 180)
out.append('<text x="18" y="212">storage</text><text x="18" y="227">granule (some)</text>')
path("M112 216L230 221", INK, 0.8)
label(150, 312, "fimbriae (some)", 210, 272, dy=-12)
label(330, 312, "nucleoid (DNA)", 322, 214, core=True, dy=-12)
label(500, 312, "ribosomes", 441, 225, core=True, dy=-12)
out.append('<text x="18" y="22"><tspan font-weight="bold">Bold: in all (or nearly all) bacteria.</tspan>  Plain: only in some. Not to scale.</text>')

# bottom strip
path("M18 332H682", INK, 0.6, ' stroke-dasharray="4 4"')
out.append('<text x="18" y="354" font-weight="bold">Arrangements of flagella</text>')
names = ["atrichous", "monotrichous", "lophotrichous", "amphitrichous", "peritrichous"]
sub = ["none", "one", "tuft at one pole", "one at each pole", "all over"]
for k, (n, s) in enumerate(zip(names, sub)):
    cx, cy = 75 + 138 * k, 396
    d = ""
    if k in (1, 3):
        d += wave(cx + 22, cy, 3, 0, 11, 4)
    if k == 3:
        d += wave(cx - 22, cy, -3, 0, 11, 4)
    if k == 2:
        d += "".join(wave(cx + 20, cy + 3 * j, 3, 1.3 * j, 11, 3) for j in (-1, 0, 1))
    if k == 4:
        d += "".join(wave(cx + x, cy + 9 * j, 0.6 * x / 10, 2 * j, 10, 3) for x in (-14, 0, 14) for j in (-1, 1))
        d += wave(cx + 22, cy, 2, 0, 9, 3) + wave(cx - 22, cy, -2, 0, 9, 3)
    if d:
        path(d, INK, 1.4)
    out.append(f'<rect x="{cx - 22}" y="{cy - 9}" width="44" height="18" rx="9" fill="#fff" stroke="{OCHRE}" stroke-width="2.4"/>')
    out.append(f'<text x="{cx}" y="440" text-anchor="middle">{n}</text>'
               f'<text x="{cx}" y="456" text-anchor="middle" font-size="11" font-style="italic">{s}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
