"""Receptor classes with their relays, and why fast breakdown makes a fast messenger.

Left: four receptor classes (schematic, not to scale) and what each does inside the cell.
Right: messenger amount m(t) from dm/dt = s - k m with production s on from 0 to 10 s,
for k = 1 and 0.1 per second, each scaled to its own steady level s/k (illustrative rates).
Used by content/physiology/cell-physiology/receptors-and-second-messengers.md
"""
from math import exp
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
svg(680, 360)
o.append(f'<path d="M10 100H420V124H10Z" fill="{OCHRE}" fill-opacity=".2" stroke="{OCHRE}"/>')
text(186, 92, "OUTSIDE", 'font-size="11"')
text(196, 138, "INSIDE", 'font-size="11"')
for x, a, b in ((62, "ion", "channel"), (160, "G-protein-", "coupled"), (268, "enzyme-", "linked"), (372, "intra-", "cellular")):
    text(x, 18, a, MID + ' font-weight="bold"')
    text(x, 33, b, MID + ' font-weight="bold"')
dot = lambda x, y: o.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{RED}"/>')
box = lambda x, y, w, h, c: o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="white" stroke="{c}" stroke-width="2"/>')
# ion channel
box(44, 88, 13, 48, BLUE)
box(69, 88, 13, 48, BLUE)
dot(50, 80)
arrow("M63 64V168", "g")
text(62, 186, "ions flow", MID)
text(62, 58, "ions", MID)
text(62, 204, "voltage", MID)
text(62, 219, "changes", MID)
# GPCR
path("M136 124V98q3-6 6 0V126q3 6 6 0V98q3-6 6 0V126q3 6 6 0V98q3-6 6 0V126q3 6 6 0V98", BLUE, 3)
dot(154, 84)
box(134, 142, 52, 22, GREEN)
text(160, 158, "G", MID)
arrow("M160 166V186")
box(126, 188, 68, 22, GREEN)
text(160, 204, "enzyme", MID)
arrow("M160 212V232", "r", 3)
text(160, 250, "messenger", MID + f' fill="{RED}" font-weight="bold"')
text(160, 265, "such as cAMP", MID)
arrow("M160 272V290")
text(160, 306, "protein kinase", MID)
# enzyme-linked
for x in (250, 278):
    path(f"M{x} 84V146", BLUE, 5)
    o.append(f'<rect x="{x - 9}" y="144" width="18" height="24" rx="4" fill="{BLUE}"/>')
dot(264, 82)
text(264, 188, "adds phosphate", MID)
text(264, 203, "to proteins", MID)
arrow("M264 210V228")
text(264, 246, "relay of", MID)
text(264, 261, "proteins", MID)
# intracellular
dot(372, 62)
arrow("M372 72V146", "r", 1.6, 'stroke-dasharray="5 3"')
path("M352 150v26h40v-26q-8 10-20 10t-20-10z", BLUE, 2, "", "white")
dot(372, 154)
arrow("M372 180V206")
o.append(f'<ellipse cx="368" cy="242" rx="50" ry="33" fill="white" stroke="{INK}" stroke-width="1.5"/>')
text(368, 238, "nucleus:", MID)
text(368, 254, "gene activity", MID)
text(62, 336, "milliseconds", MID)
text(160, 336, "seconds", MID)
text(264, 336, "minutes, hours", MID)
text(368, 336, "often hours", MID)
text(14, 354, "usual time scale of the effect; red dots are the signal molecule", 'font-size="11"')
# plot
X0, X1, Y0, Y1 = 470, 664, 280, 90
px = lambda t: X0 + (X1 - X0) * t / 30
py = lambda m: Y0 - m * (Y0 - Y1)
o.append(f'<rect x="{round(px(0))}" y="{Y0 + 24}" width="{round(px(10) - X0)}" height="8" fill="{OCHRE}"/>')
text(round(px(10)) + 6, Y0 + 32, "signal on", f'fill="{OCHRE}"')
path(f"M{X0} {Y1 - 8}V{Y0}H{X1}")
for t in (0, 10, 20, 30):
    path(f"M{round(px(t))} {Y0}v5")
    text(round(px(t)), Y0 + 18, t, MID)
for m, s in ((0, "0"), (.5, "0.5"), (1, "1")):
    path(f"M{X0} {round(py(m))}h-5")
    text(X0 - 8, round(py(m)) + 4, s, END)


def m(t, k):
    on = 1 - exp(-k * min(t, 10))
    return on * exp(-k * max(t - 10, 0))


for k, c, d in ((1, RED, ""), (.1, BLUE, "7 4")):
    line([(px(t / 2), py(m(t / 2, k))) for t in range(61)], c, 2.4, f'stroke-dasharray="{d}"' if d else "")
text(544, 122, "fast breakdown,", f'fill="{RED}"')
text(544, 137, "1 per second", f'fill="{RED}"')
text(574, 186, "slow, 0.1", f'fill="{BLUE}"')
text(574, 201, "per second", f'fill="{BLUE}"')
text(567, 328, "time (s)", MID)
text(567, 44, "messenger, as a fraction", MID + ' font-weight="bold"')
text(567, 60, "of its own steady level", MID + ' font-weight="bold"')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
