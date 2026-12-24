"""MHC class I and class II molecules: chains, domains and the peptide-binding groove.

Upper row: side view on the cell membrane. Lower row: the groove seen from the T cell, with a
peptide of 9 residues in a closed groove and one of 15 in an open groove.

Used by content/immunology/antigen-presentation/mhc-molecules.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/antigen-presentation/mhc-class-i-and-ii.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 470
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


def circle(x, y, r, fill="white", c=INK, w=1.5, extra=""):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8):
    """Straight arrow with a filled head drawn as its own path."""
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)

for x0, n in ((20, 0), (360, 1)):
    title(x0 + 150, 22, ("MHC class I", "MHC class II")[n])
    # membrane
    path(f"M{x0} 226H{x0 + 300}M{x0} 244H{x0 + 300}", INK, 1.2)
    text(x0 + 296, 239, "membrane", "end", INK, ' font-size="11"')
    text(x0 + 296, 262, "inside of the cell", "end", INK, ' font-size="11"')


def dom(x, y, s, c, light):
    o.append(f'<rect x="{x}" y="{y}" width="74" height="56" rx="16" fill="{light}" stroke="{c}" stroke-width="2"/>')
    text(x + 37, y + 33, s, "middle")


# class I: one heavy chain (red) and beta-2-microglobulin (blue)
dom(60, 90, "α1", RED, "#f2dcd7")
dom(138, 90, "α2", RED, "#f2dcd7")
dom(138, 152, "α3", RED, "#f2dcd7")
dom(60, 152, "β2m", BLUE, "#d3e0ea")
path("M175 208V256", RED, 4)
text(220, 122, "heavy chain,", "start", RED)
text(220, 137, "three domains,", "start", RED)
text(220, 152, "one anchor", "start", RED)
text(220, 186, "β2m: β2-micro-", "start", BLUE)
text(220, 201, "globulin", "start", BLUE)
# class II: alpha chain (red) and beta chain (blue)
dom(400, 90, "α1", RED, "#f2dcd7")
dom(400, 152, "α2", RED, "#f2dcd7")
dom(478, 90, "β1", BLUE, "#d3e0ea")
dom(478, 152, "β2", BLUE, "#d3e0ea")
path("M437 208V256", RED, 4)
path("M515 208V256", BLUE, 4)
text(560, 122, "two chains,", "start")
text(560, 137, "each with", "start")
text(560, 152, "its anchor", "start")
# peptides seen end on, in the groove
for x in (136, 476):
    circle(x, 82, 7, OCHRE)
    text(x + 14, 76, "peptide in the groove", "start")
    text(x, 58, "T cell receptor binds from above", "middle", INK, ' font-size="11"')

# lower row: groove from above
ZIG = lambda x, y, n: f"M{x} {y}" + "".join(f"L{x + 9 * i} {y + (8 if i % 2 else 0)}" for i in range(1, n + 1))
text(170, 296, "closed ends: peptides of about 8 to 11", "middle")
text(510, 296, "open ends: longer peptides, core of 9", "middle")
path(ZIG(80, 318, 20), RED, 5)
path(ZIG(80, 392, 20), RED, 5)
path("M68 326Q56 358 68 390M272 326Q284 358 272 390", INK, 4)
path(ZIG(420, 318, 20), RED, 5)
path(ZIG(420, 392, 20), BLUE, 5)
for x0, n, a in ((90, 9, (1, 8)), (370, 15, (3, 6, 8, 11))):
    for i in range(n):
        x = x0 + 20 * i
        if i in a:
            o.append(f'<rect x="{x - 8}" y="351" width="16" height="16" fill="{OCHRE}" stroke="{INK}" stroke-width="1.5"/>')
        else:
            circle(x, 359, 7)
text(170, 428, "α1 helix above, α2 helix below", "middle")
text(510, 428, "α1 helix above, β1 helix below", "middle")
text(340, 454, "circles: residues of the peptide; filled squares: anchor residues, which point into pockets of the groove", "middle", INK, ' font-size="11"')

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
