"""Changes along the basal ganglia pathways in parkinsonism, and a toy model of the silent phase.

Left: after Galvan et al. 2015 (doi 10.3389/fnana.2015.00005), mostly from animal models.
Right: dopamine level d against the share x of terminals lost, s = 1 - x: without compensation d = s, with it
d = s (1 + K) / (s + K), K = 0.2. Release limits 0.75 (weak action) and 0.4 (strong action) come from the toy
model on the basal ganglia page. All model values are illustrative.
Used by content/neuroscience/neurological-disorders/parkinsons-disease.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 380
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">']


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


def path(d, c=INK, w=2, extra=""):
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"{extra}/>')


def box(x, y, w, h, *lines):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#f4efe6" stroke="{INK}" stroke-width="1.2"/>')
    for i, s in enumerate(lines):
        text(x + w // 2, y + h // 2 + 4 + round(14 * (i - (len(lines) - 1) / 2)), s, "middle")


def exc(x, y0, y1, w):
    path(f"M{x} {y0}V{y1}M{x - 6} {y1 - 7}L{x} {y1}L{x + 6} {y1 - 7}", GREEN, w)


def inh(x, y0, y1, w, dash=""):
    path(f"M{x} {y0}V{y1}", RED, w, dash)
    path(f"M{x - 8} {y1}H{x + 8}", RED, 3.4)


B = ' font-weight="bold" font-size="12"'
THIN = ' stroke-dasharray="4 4"'
text(10, 18, "When dopamine is lost", extra=B)
box(10, 34, 104, 36, "substantia nigra", "cells lost")
path("M114 52H164M157 46L164 52L157 58", OCHRE, 1.6, THIN)
box(166, 34, 134, 36, "striatum")
text(180, 88, "indirect", "end")
text(180, 102, "more active", "end")
text(296, 88, "direct")
text(296, 102, "less active")
inh(192, 70, 116, 4)
box(136, 120, 112, 34, "external pallidum", "less active ↓")
inh(192, 154, 188, 1.6, THIN)
box(136, 192, 112, 34, "subthalamic n.", "more active ↑")
exc(192, 226, 260, 4)
inh(286, 70, 260, 1.6, THIN)
box(136, 264, 164, 34, "output nuclei (GPi, SNr)", "more active ↑")
inh(218, 298, 330, 4)
box(136, 334, 164, 34, "thalamus and brainstem", "held back")
text(10, 180, "Line width:")
path("M12 194H44", INK, 4)
text(50, 198, "stronger")
path("M12 212H44", INK, 1.6, THIN)
text(50, 216, "weaker")
path("M12 234H40M33 228L40 234L33 240", GREEN, 2)
text(50, 238, "excites")
path("M12 256H40", RED, 2)
path("M40 249V263", RED, 3.4)
text(50, 260, "inhibits")
# --- right ---
X0, Y0, PW, PH = 420, 316, 200, 240
text(384, 18, "Toy model of the silent phase", extra=B)
text(384, 40, "dopamine level d")
K = 0.2
X = lambda x: round(X0 + PW * x)
Y = lambda v: round(Y0 - PH * v)
path(f"M{X0} {Y(1.05)}V{Y0}H{X0 + PW}", INK, 1.2)
for v, l in ((0, "0"), (0.4, "0.4"), (0.75, "0.75"), (1, "1")):
    path(f"M{X0 - 4} {Y(v)}H{X0}", INK, 1.2)
    text(X0 - 8, Y(v) + 4, l, "end")
for v in (0, 25, 50, 75, 100):
    path(f"M{X(v / 100)} {Y0}V{Y0 + 4}", INK, 1.2)
    text(X(v / 100), Y0 + 18, v, "middle")
text(X0 + PW // 2, Y0 + 36, "dopamine terminals lost (%)", "middle")
for v in (0.75, 0.4):
    path(f"M{X0} {Y(v)}H{X0 + PW}", INK, 1.2, ' stroke-dasharray="3 4"')
text(X0 + PW + 6, Y(0.75) - 1, "weak")
text(X0 + PW + 6, Y(0.75) + 13, "action")
text(X0 + PW + 6, Y(0.4) - 1, "strong")
text(X0 + PW + 6, Y(0.4) + 13, "action")
f = lambda x: (1 - x) * (1 + K) / (1 - x + K)
path(f"M{X(0)} {Y(1)}L{X(1)} {Y(0)}", INK, 1.8, ' stroke-dasharray="8 4"')
xs = [0, .2, .4, .5, .6, .7, .75, .8, .84, .88, .91, .94, .96, .98, 1]
path("M" + "L".join(f"{X(x)} {Y(f(x))}" for x in xs), BLUE, 2.6)
text(X(.52), Y(.95), "with compensation", c=BLUE)
text(X(.04), Y(.52), "without", c=INK)
for v in (0.75, 0.4):
    s = v * K / (1 + K - v)
    print(v, "reached at loss", round(1 - s, 3), "without compensation", 1 - v)
    o.append(f'<circle cx="{X(1 - s)}" cy="{Y(v)}" r="4" fill="#fff" stroke="{BLUE}" stroke-width="2"/>')
    text(X(1 - s) - 6, Y(v) + 16, f"{round(100 * (1 - s))} %", "end", BLUE)
print({x: round(f(x), 3) for x in (0, .3, .5, .7, .8, .9, 1)})
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n")
