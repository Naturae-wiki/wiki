"""Where pattern recognition receptors sit.

One cell with receptors at the surface, in an endosome and in the cytosol, their ligands; letters give the main outputs.
Used by content/immunology/innate-immunity/pattern-recognition-receptors.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/innate-immunity/pattern-recognition-receptor-map.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
LRED, LBLUE, LOCHRE, LGREEN = "#f2dcd7", "#d3e0ea", "#eadfc8", "#dfe8d3"
W, H = 680, 430
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{x}" y="{y}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="middle"):
    text(x, y, s, anchor, INK, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def circle(x, y, r, fill="white", c=INK, w=1.5):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"/>')


def rect(x, y, w, h, fill="white", c=INK, sw=1.5, rx=0, extra=""):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
             f'stroke="{c}" stroke-width="{sw}"{extra}/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8):
    """Straight arrow with a filled head drawn as its own path."""
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


def tlr(x, y, c, light):
    """Receptor in the surface membrane: curved ligand-binding part outside, signalling part inside."""
    path(f"M{x} {y}v-14q-16 -14 0 -28", c, 4)
    path(f"M{x} {y}v16", c, 2.5)
    circle(x, y + 20, 6, light, c, 1.8)


def tags(x, y, letters):
    """Letters of the outputs, centred on x."""
    for i, s in enumerate(letters):
        cx = x - 11 * (len(letters) - 1) + 22 * i
        circle(cx, y, 9, LOCHRE, INK, 1.2)
        text(cx, y + 4, s, "middle")


text(12, 18, "outside the cell")
rect(8, 112, 664, 8, LOCHRE, OCHRE, 1.5)
text(12, 142, "cytosol")

for x, name, lig, t in ((130, "TLR2 + 1 or 6", "lipoproteins", "A"), (290, "TLR4 + MD-2", "lipopolysaccharide", "AC"),
                        (440, "TLR5", "flagellin", "A"), (590, "C-type lectins", "microbial sugars", "A")):
    tlr(x, 108, BLUE, LBLUE)
    text(x, 40, lig, "middle", RED)
    text(x, 56, name, "middle", BLUE)
    tags(x + 28 + 11 * (len(t) - 1), 134, t)

o.append(f'<ellipse cx="160" cy="250" rx="148" ry="82" fill="{LRED}" stroke="{INK}" stroke-width="2"/>')
text(160, 192, "endosome", "middle")
for x, name, l1, l2 in ((70, "TLR3", "double-str.", "RNA"), (160, "TLR7, TLR8", "single-str.", "RNA"), (250, "TLR9", "CpG", "DNA")):
    text(x, 218, l1, "middle", RED)
    text(x, 233, l2, "middle", RED)
    text(x, 256, name, "middle", BLUE)
    path(f"M{x - 14} 264h28", BLUE, 4)
    tags(x, 284, "AC")

for x, y, name, lig, t in ((400, 196, "NOD1, NOD2", "peptidoglycan pieces", "A"), (400, 280, "NLRP3", "crystals, ATP", "B"),
                           (575, 196, "RIG-I, MDA5", "viral RNA", "AC"), (575, 280, "cGAS", "DNA in the cytosol", "C")):
    rect(x - 60, y, 120, 24, LGREEN, GREEN, 1.8, 6)
    text(x, y + 16, name, "middle")
    text(x, y - 7, lig, "middle", RED)
    tags(x, y + 36, t)

for x, k, a, b in ((12, "A", "NF-κB", "inflammatory cytokines"), (240, "B", "caspase-1", "active IL-1β, IL-18"),
                   (468, "C", "IRF factors", "type I interferons")):
    rect(x, 350, 200, 44, "white", INK, 1.8, 6)
    tags(x + 16, 372, k)
    text(x + 34, 368, a, "start", INK, ' font-weight="bold"')
    text(x + 34, 385, b)
text(12, 416, "Red: what is detected. Blue: receptors in membranes. Green: receptors in the cytosol.")

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
