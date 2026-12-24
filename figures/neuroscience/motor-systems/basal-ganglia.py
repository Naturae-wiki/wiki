"""Signs along the basal ganglia pathways, and a toy model of selection at different dopamine levels.

Left: after Galvan et al. 2015 (doi 10.3389/fnana.2015.00005) and Zeugin and Ionta 2021 (doi 10.3390/brainsci11060705).
Right: output activity O_i = 60 - (1 + d) c_i + (1 - d) (c_A + c_B), cut off at 0, with c_A = 40, c_B = 20 and
a release threshold of 40. All model values are illustrative.
Used by content/neuroscience/motor-systems/basal-ganglia.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/motor-systems/basal-ganglia.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 390
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">']


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


def path(d, c=INK, w=2.2, extra=""):
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"{extra}/>')


def box(x, y, w, h, *lines):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#f4efe6" stroke="{INK}" stroke-width="1.2"/>')
    for i, s in enumerate(lines):
        text(x + w // 2, y + h // 2 + 4 + round(13 * (i - (len(lines) - 1) / 2)), s, "middle")


def down(x, y0, y1):  # excitation: solid, open arrowhead
    path(f"M{x} {y0}V{y1}M{x - 6} {y1 - 7}L{x} {y1}L{x + 6} {y1 - 7}", GREEN)


def bar(d, x, y, vertical=False):  # inhibition: ends in a bar
    path(d, RED)
    path(f"M{x} {y - 8}V{y + 8}" if vertical else f"M{x - 8} {y}H{x + 8}", RED, 3.4)


B = ' font-weight="bold" font-size="12"'
text(10, 18, "The pathways and their signs", extra=B)
box(10, 32, 340, 24, "cerebral cortex")
box(80, 100, 120, 40, "striatum", " ")
text(106, 134, "D1", "middle")
text(184, 134, "D2", "middle")
box(170, 180, 70, 30, "GPe")
box(262, 180, 78, 30, "STN")
box(80, 262, 260, 28, "output nuclei: GPi and SNr")
box(80, 332, 120, 28, "thalamus")
box(10, 180, 60, 30, "SNc")
down(140, 56, 98)
down(302, 56, 178)
bar("M106 140V258", 106, 258)
bar("M184 140V176", 184, 176)
bar("M240 195H258", 258, 195, True)
down(302, 210, 260)
bar("M140 290V328", 140, 328)
# dopamine
path("M40 180V120H76", OCHRE, 2.2, ' stroke-dasharray="5 4"')
path("M69 114L76 120L69 126", OCHRE)
text(12, 98, "dopamine", c=OCHRE)
# back to cortex
path("M200 346H364V44H352M359 38L352 44L359 50", GREEN)
text(112, 234, "direct", c=INK)
text(192, 158, "indirect")
text(296, 120, "hyperdirect", "end")
text(10, 380, "Green arrow excites, red bar inhibits, ochre dashes: dopamine.")
# model
X, Y, SX, SY = 432, 306, 220, 2.4
text(410, 18, "Selection in a toy model", extra=B)
text(410, 38, "output activity (arbitrary units)")
path(f"M{X} 58V{Y}H{X + SX}", INK, 1.2)
for v in (0, 40, 80):
    path(f"M{X - 4} {Y - round(SY * v)}H{X}", INK, 1.2)
    text(X - 7, Y - round(SY * v) + 4, v, "end")
cA, cB, th = 40, 20, 40
f = lambda c, d: max(0, 60 - (1 + d) * c + (1 - d) * (cA + cB))
N = 20
for c, col, dash in ((cA, BLUE, ""), (cB, OCHRE, ' stroke-dasharray="6 4"')):
    path("M" + "L".join(f"{X + round(SX * i / N)} {Y - round(SY * f(c, i / N))}" for i in range(N + 1)), col, 2.6, dash)
path(f"M{X} {Y - round(SY * th)}H{X + SX}", INK, 1.2, ' stroke-dasharray="2 4"')
for d in (0.4, 0.75):
    x = X + round(SX * d)
    path(f"M{x} 96V{Y}", "#8b8378", 1)
text(X + 4, Y - round(SY * th) + 14, "threshold 40")
text(X + 104, 80, "action B (weak drive)", c=OCHRE)
text(X + 8, 262, "action A", c=BLUE)
text(X + 8, 275, "(strong drive)", c=BLUE)
for x, s in ((44, ("none", "released")), (127, ("only A", "released")), (194, ("both", "released"))):
    text(X + x, Y + 34, s[0], "middle")
    text(X + x, Y + 47, s[1], "middle")
for d in ("0", "0.4", "0.75", "1"):
    x = X + round(SX * float(d))
    path(f"M{x} {Y}v4", INK, 1.2)
    text(x, Y + 17, d, "middle")
text(X + SX // 2, Y + 70, "dopamine level d", "middle")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
print([(d, f(cA, d), f(cB, d)) for d in (0, .1, .4, .5, .75, .9, 1)])
