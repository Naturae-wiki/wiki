"""Cell volume in hypertonic, isotonic and hypotonic fluid.

Left: a red blood cell seen edge-on in three fluids (schematic); arrows show net water flow.
Right: relative volume V/V0 = b + (1 - b) c0/c with b = 0.4 (assumed non-solvent fraction),
c0 = 290 mOsm/L, and the volume at which a red cell of 90 fL and 140 square micrometres
(assumed) has become a sphere and can swell no more.
Used by content/physiology/cell-physiology/osmosis-and-cell-volume.md
"""
from math import pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
MID, END = 'text-anchor="middle"', 'text-anchor="end"'


def svg(w, h):
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
             f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">')
    for k, c in (("r", RED), ("b", BLUE), ("g", GREEN), ("o", OCHRE), ("i", INK)):
        o.append(f'<marker id="{k}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" '
                 f'orient="auto"><path d="M0 0L8 4L0 8z" fill="{c}"/></marker>')


def text(x, y, s, a=""):
    o.append(f'<text x="{x}" y="{y}" {a}>{s}</text>')


def path(d, c=INK, w=1.5, a="", f="none"):
    o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" {a}/>')


def arrow(d, k="i", w=1.8, a=""):
    path(d, {"r": RED, "b": BLUE, "g": GREEN, "o": OCHRE, "i": INK}[k], w, f'marker-end="url(#{k})" {a}')


def line(pts, c, w=2.4, a=""):
    o.append(f'<polyline points="{" ".join(f"{round(x)},{round(y)}" for x, y in pts)}" fill="none" '
             f'stroke="{c}" stroke-width="{w}" {a}/>')


o = []
svg(680, 330)
o.append(f'<rect x="8" y="50" width="360" height="172" fill="{BLUE}" fill-opacity=".08"/>')
for x, a, b in ((68, "hypertonic", "580 mOsm/L"), (188, "isotonic", "290 mOsm/L"), (308, "hypotonic", "145 mOsm/L")):
    text(x, 20, a, MID + ' font-weight="bold"')
    text(x, 38, b, MID)
for x in (128, 248):
    path(f"M{x} 50V222", INK, 1, 'stroke-dasharray="2 4"')
C = f'fill="{RED}" fill-opacity=".35" stroke="{RED}" stroke-width="2"'
# shrunken, crenated
pts = "M68 104l7 9 9-7 1 11 12-3-5 11 11 3-10 7 9 8-12 1 3 11-11-4-3 11-8-8-6 9-4-11-10 5 2-11-12-1 8-8-10-7 11-4-5-10 12 2 0-11 8 6z"
o.append(f'<path d="{pts}" {C} stroke-linejoin="round"/>')
o.append(f'<path d="M150 136c0-26 20-24 38-13 18-11 38-13 38 13s-20 24-38 13c-18 11-38 13-38-13z" {C}/>')
o.append(f'<circle cx="308" cy="136" r="33" {C}/>')
for x, y, u, w in ((40, 120, -18, -14), (98, 120, 18, -14), (42, 152, -18, 14), (96, 152, 18, 14)):
    arrow(f"M{x} {y}l{u} {w}", "b")
for x, y, u, w in ((264, 92, 16, 16), (352, 92, -16, 16), (264, 180, 16, -16), (352, 180, -16, -16)):
    arrow(f"M{x} {y}l{u} {w}", "b")
arrow("M174 84V112", "b")
arrow("M202 112V84", "b")
text(68, 212, "water leaves", MID + f' fill="{BLUE}"')
text(188, 212, "equal exchange", MID + f' fill="{BLUE}"')
text(308, 212, "water enters", MID + f' fill="{BLUE}"')
B, C0 = .4, 290
rel = lambda c: B + (1 - B) * C0 / c
for x, c in ((68, 580), (188, 290), (308, 145)):
    text(x, 244, f"volume × {rel(c):.1f}", MID)
text(188, 276, "Solutes that cannot cross the membrane decide;", MID)
text(188, 292, "computed for a cell that is 40 % solid volume.", MID)
# plot
X0, X1, Y0, Y1 = 430, 664, 270, 40
px = lambda c: round(X0 + (X1 - X0) * (c - 100) / 500)
py = lambda v: round(Y0 - v / 2.2 * (Y0 - Y1))
path(f"M{X0} {Y1}V{Y0}H{X1}")
for c in range(100, 601, 100):
    path(f"M{px(c)} {Y0}v5")
    text(px(c), Y0 + 19, c, MID)
for v in (0, .5, 1, 1.5, 2):
    path(f"M{X0} {py(v)}h-5")
    text(X0 - 8, py(v) + 4, f"{v:g}", END)
vmax = 4 / 3 * pi * sqrt(140 / 4 / pi) ** 3 / 90
path(f"M{X0} {py(vmax)}H{X1}", RED, 1.8, 'stroke-dasharray="6 4"')
text(X1, py(vmax) - 8, "red cell is a sphere: bursts beyond", END + f' fill="{RED}"')
path(f"M{X0} {py(B)}H{X1}", OCHRE, 1.8, 'stroke-dasharray="2 3"')
text(X1, py(B) + 16, "solid part, cannot leave", END + f' fill="{OCHRE}"')
path(f"M{X0} {py(1)}H{px(290)}V{Y0}", INK, 1, 'stroke-dasharray="2 4"')
line([(px(c), py(rel(c))) for c in range(110, 601, 10)], BLUE)
for c in (145, 290, 580):
    o.append(f'<circle cx="{px(c)}" cy="{py(rel(c))}" r="4" fill="{BLUE}"/>')
text(547, 308, "impermeant solutes outside (mOsm/L)", MID)
text(0, 0, "volume / normal volume", f'{MID} transform="translate(396 155) rotate(-90)"')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
