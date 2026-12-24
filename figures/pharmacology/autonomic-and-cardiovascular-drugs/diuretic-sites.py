"""Sites of action of the diuretic classes along one nephron, with shares of sodium.

Used by content/pharmacology/autonomic-and-cardiovascular-drugs/diuretic-drug-classes.md
Scheme, not to scale. Shares of filtered sodium reabsorbed in the thick ascending limb
(25-30 %) and the distal convoluted tubule (5-10 %) are rounded values from a review.
Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 400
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


text(12, 22, "One nephron and the sites of diuretics", bold=True, size=13)
# glomerulus and tubule
o.append(f'<circle cx="60" cy="110" r="22" fill="none" stroke="{INK}" stroke-width="2"/>')
text(60, 114, "filter", "middle", size=11)
T = "M82 110H190"
path(T, OCHRE, 12)
path("M190 110V300Q190 330 220 330Q250 330 250 300V230", INK, 5)
path("M250 230V110", BLUE, 12)
path("M250 110H400", GREEN, 12)
path("M400 104V330", RED, 12)
arrow("M400 330V362", INK, 2)
text(412, 360, "urine")
path("M20 180H440", INK, 1, "none", "3 4")
text(20, 174, "cortex", size=11)
text(20, 196, "medulla", size=11)
for x, y, n in ((136, 110, 1), (190, 250, 2), (250, 160, 3), (325, 110, 4), (400, 230, 5)):
    o.append(f'<circle cx="{x}" cy="{y}" r="11" fill="white" stroke="{INK}" stroke-width="1.5"/>')
    text(x, y + 4, n, "middle", INK, True)
text(136, 84, "proximal tubule", "middle", OCHRE, size=11)
text(262, 206, "thick ascending", c=BLUE, size=11)
text(262, 220, "limb: 25–30 % of Na", c=BLUE, size=11)
text(325, 70, "distal convoluted", "middle", GREEN, size=11)
text(325, 84, "tubule: 5–10 % of Na", "middle", GREEN, size=11)
text(392, 290, "collecting duct", "end", RED, size=11)
L = [(1, OCHRE, "Carbonic anhydrase inhibitors", "acetazolamide"),
     (1, OCHRE, "SGLT2 inhibitors", "empagliflozin"),
     (2, INK, "Osmotic diuretics", "mannitol (also at 1)"),
     (3, BLUE, "Loop diuretics", "furosemide: NKCC2"),
     (4, GREEN, "Thiazides", "hydrochlorothiazide: NCC"),
     (5, RED, "Potassium-sparing", "amiloride: ENaC;"), ]
for i, (n, c, a, b) in enumerate(L):
    y = 62 + 50 * i
    o.append(f'<circle cx="462" cy="{y - 4}" r="10" fill="white" stroke="{c}" stroke-width="2"/>')
    text(462, y, n, "middle", c, True)
    text(480, y, a, bold=True, size=11)
    text(480, y + 16, b, size=11)
text(480, 344, "spironolactone: receptor", size=11)
text(480, 360, "for aldosterone", size=11)
text(12, 390, "Not to scale. Shares are of filtered sodium and differ between sources.", size=11)

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
