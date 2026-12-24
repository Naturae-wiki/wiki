"""Where cholinergic drugs act, and competition between acetylcholine and a blocker.

Used by content/pharmacology/autonomic-and-cardiovascular-drugs/cholinergic-drugs.md
Left: scheme of a cholinergic synapse with the enzyme and the two receptor families.
Right: receptor occupancy by acetylcholine a/(1 + a + b) against a = [ACh]/K_A for a
competitive blocker at b = [B]/K_B = 0, 9 and 30; the 20 % threshold is an assumption.
Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 372
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<rect width="{W}" height="{H}" fill="white"/>', '<defs>']
for n, c in (("k", INK), ("r", RED), ("b", BLUE), ("g", GREEN)):
    o.append(f'<marker id="{n}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
             f'orient="auto"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>')
o.append('</defs>')
HEAD = {INK: "k", RED: "r", BLUE: "b", GREEN: "g"}


def text(x, y, s, anchor="start", c=INK, bold=False, size=12):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    b = ' font-weight="bold"' if bold else ""
    z = "" if size == 12 else f' font-size="{size}"'
    o.append(f'<text x="{round(x)}" y="{round(y)}"{a}{f}{b}{z}>{s}</text>')


def path(d, c=INK, w=1.5, fill="none", dash=""):
    q = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{q}/>')


def arrow(d, c=INK, w=1.5, dash=""):
    q = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"{q} marker-end="url(#{HEAD[c]})"/>')


def box(x, y, w, h, c=INK, fill="none", dash=""):
    q = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{c}" stroke-width="1.5"{q}/>')


def curve(pts, c, w=2.2, dash=""):
    path("M" + "L".join(f"{round(x)} {round(y)}" for x, y in pts), c, w, "none", dash)


text(12, 22, "Three places to act", bold=True, size=13)
# nerve ending
path("M120 34V56Q70 62 70 100H226Q226 62 176 56V34", INK, 2)
for x in (104, 128, 152, 176):
    o.append(f'<circle cx="{x}" cy="80" r="8" fill="none" stroke="{INK}"/>')
text(238, 78, "nerve ending")
arrow("M116 104V170")
text(104, 126, "ACh", "end", bold=True)
# esterase
o.append(f'<ellipse cx="186" cy="142" rx="38" ry="15" fill="none" stroke="{GREEN}" stroke-width="2"/>')
text(186, 146, "esterase", "middle", GREEN)
arrow("M122 142H146", GREEN)
text(232, 138, "3 cholinesterase")
text(232, 153, "inhibitors")
# target membrane
path("M20 186H320M20 200H320", INK, 1.5)
box(48, 176, 56, 34, BLUE, "white")
text(76, 198, "M", "middle", BLUE, True, 14)
path("M206 176V210H222V176ZM236 176V210H252V176Z", RED, 1.8, "white")
text(229, 170, "N", "middle", RED, True, 14)
text(20, 232, "1 muscarinic receptor", c=BLUE, bold=True)
text(20, 249, "G protein: slow")
text(20, 268, "+ bethanechol")
text(20, 285, "+ pilocarpine")
text(20, 304, "− atropine")
text(20, 321, "− solifenacin")
text(186, 232, "2 nicotinic receptor", c=RED, bold=True)
text(186, 249, "ion channel: fast")
text(186, 268, "+ suxamethonium,")
text(198, 283, "then block")
text(186, 304, "− rocuronium")
text(186, 321, "− vecuronium")
text(20, 352, "+ activates   − blocks", size=11)
# plot
X = lambda a: 400 + 260 * a / 6
Y = lambda s: 300 - 250 * s / 100
text(352, 22, "Muscle receptors held by ACh (%)", bold=True, size=13)
path("M400 50V300H660")
for s in range(0, 101, 20):
    path(f"M396 {round(Y(s))}H400")
    text(392, Y(s) + 4, s, "end", size=11)
for a in range(7):
    path(f"M{round(X(a))} 300V304")
    text(X(a), 318, a, "middle", size=11)
text(530, 338, "ACh relative to its K", "middle")
path(f"M400 {round(Y(20))}H660", OCHRE, 1.5, "none", "2 3")
for b, c, d in ((0, INK, ""), (9, BLUE, "8 4"), (30, RED, "3 3")):
    curve([(X(i / 10), Y(100 * (i / 10) / (1 + i / 10 + b))) for i in range(0, 61, 2)], c, 2.2, d)
text(530, 78, "no blocker", "middle")
text(610, 194, "blocker 9", "middle", BLUE)
text(610, 288, "blocker 30", "middle", RED)
text(658, 244, "threshold 20", "end", OCHRE, size=11)
text(400, 360, "threshold and concentrations are invented", size=11)

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
