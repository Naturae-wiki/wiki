"""Water-soluble and fat-soluble hormones at their target cells, and what carriers do.

Left: a peptide hormone acts on a surface receptor; a steroid hormone leaves its carrier,
enters the cell and changes gene reading. Right: computed fall of the blood level after
secretion stops, for free fractions 100 %, 10 % and 1 %; half-life = 3 min / free fraction.
Used by content/physiology/endocrine-physiology/hormone-signalling.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 380
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     '<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto">'
     f'<path d="M0 0 L8 4 L0 8 Z" fill="{INK}"/></marker></defs>',
     f'<rect width="{W}" height="{H}" fill="#fff"/>']


def t(x, y, s, a="start", c=INK, w=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{w}>{s}</text>')


def p(d, c=INK, w=1.5, fill="none", e=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{e}/>')


def ar(d):
    p(d, e=' marker-end="url(#a)"')


def pep(x, y):
    o.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{BLUE}"/>')


def ster(x, y):
    o.append(f'<rect x="{x-5}" y="{y-5}" width="10" height="10" fill="{OCHRE}" stroke="{INK}" stroke-width="0.8"/>')


def carrier(x, y):
    p(f"M{x-13} {y-6} Q{x-15} {y+12} {x} {y+12} Q{x+15} {y+12} {x+13} {y-6} L{x+7} {y-6} V{y+6} H{x-7} V{y-6} Z", INK, 1, "#d8d2ca")


B = ' font-weight="bold"'
t(105, 18, "Peptide: glucagon", "middle", BLUE, B)
t(315, 18, "Steroid: cortisol", "middle", OCHRE, B)
o.append('<rect x="8" y="26" width="404" height="70" fill="#f8ebe8" stroke="#c9a59d"/>')
t(16, 90, "blood", c=RED)
for x, y in ((60, 46), (104, 58), (150, 44), (128, 76)):
    pep(x, y)
for x, y in ((250, 46), (300, 62), (350, 44), (386, 70)):
    carrier(x, y)
    ster(x, y - 1)
ster(330, 82)
t(66, 82, "free", c=BLUE)
t(222, 90, "most is carried")
# cells
for x in (8, 218):
    o.append(f'<rect x="{x}" y="146" width="194" height="222" rx="18" fill="#fbf8f4" stroke="{INK}" stroke-width="2.5"/>')
# peptide cell
p("M90 140 V134 H100 V124 M120 140 V134 H110 V124", BLUE, 2)
o.append(f'<rect x="92" y="138" width="26" height="22" fill="#cfdde6" stroke="{BLUE}"/>')
pep(105, 124)
ar("M105 82 V112")
t(126, 130, "surface")
t(126, 142, "receptor")
ar("M105 164 V186")
t(105, 202, "second messenger", "middle")
ar("M105 208 V230")
t(105, 246, "proteins already", "middle")
t(105, 260, "present are changed", "middle")
t(105, 300, "seconds to minutes", "middle", w=B)
t(105, 340, "(slower gene effects", "middle")
t(105, 354, "can follow)", "middle")
# steroid cell
ar("M330 92 V176")
t(338, 120, "crosses the")
t(338, 134, "membrane")
carrier(330, 196)
ster(330, 190)
t(308, 196, "receptor", "end")
t(308, 210, "inside", "end")
o.append(f'<ellipse cx="315" cy="264" rx="76" ry="32" fill="#efe6d6" stroke="{INK}"/>')
ar("M330 212 V240")
p("M262 262 Q275 250 288 262 T314 262 T340 262 T366 262 M262 262 Q275 274 288 262 T314 262 T340 262 T366 262", RED, 1.5)
t(315, 286, "genes read", "middle")
ar("M315 298 V312")
t(315, 326, "new proteins", "middle")
t(315, 350, "tens of minutes to hours", "middle", w=B)

# plot
X0, Y0, PW, PH = 474, 300, 190, 220
sx = lambda m: X0 + PW * m / 60
sy = lambda c: Y0 - PH * c / 100
t(430, 18, "After secretion stops (computed)", w=B)
t(430, 40, "blood level, % of start")
for c in (0, 50, 100):
    y = round(sy(c))
    p(f"M{X0} {y} H{X0+PW}", "#ddd6cd", 1)
    t(X0 - 6, y + 4, c, "end")
for m in (0, 20, 40, 60):
    t(round(sx(m)), Y0 + 18, m, "middle")
t(X0 + PW // 2, Y0 + 38, "time, minutes", "middle")
p(f"M{X0} {Y0-PH} V{Y0} H{X0+PW}")
for f, c, d in ((1.0, BLUE, "7 4"), (0.1, GREEN, "2 3"), (0.01, OCHRE, "")):
    h = 3 / f
    pts = " ".join(f"{sx(m):.0f},{sy(100 * 2 ** (-m / h)):.0f}" for m in range(0, 61, 2 if f == 1 else 5))
    o.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2.5"' + (f' stroke-dasharray="{d}"' if d else "") + "/>")
t(664, 122, "1 % free: 300 min", "end", OCHRE)
t(668, 170, "10 % free: 30 min", "end", GREEN)
t(532, 288, "all free: 3 min", c=BLUE)
t(430, 362, "Labels give the half-life.")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
