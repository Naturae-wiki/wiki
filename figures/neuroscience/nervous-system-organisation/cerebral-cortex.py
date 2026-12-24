"""Cerebral cortex: main areas on the side of the left hemisphere, and the six layers to scale.

Left: lateral view, front on the left, boundaries simplified. Right: layer thickness in proportion to
the shares used as training profile in Wagstyl et al. 2020 (BigBrain), normalised here to 100 %,
with the main inputs and outputs.
Used by content/neuroscience/nervous-system-organisation/cerebral-cortex.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/nervous-system-organisation/cerebral-cortex.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 400
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="middle", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, col, w=1.5, fill="none", op=1, extra=""):
    out.append(f'<path d="{d}" fill="{fill}" fill-opacity="{op}" stroke="{col}" stroke-width="{w}"{extra}/>')


B = ' font-weight="bold"'
S = ' font-size="11"'
# ---- lateral view
text(180, 16, "Areas, left hemisphere from the side", extra=B)
path("M20 190C16 110 100 62 196 62C290 62 350 118 352 188C352 226 326 246 296 242C270 272 206 284 150 274"
     "C104 268 88 246 104 224C66 238 24 234 20 190Z", INK, 1.5, OCHRE, .1)
path("M168 63L196 62C196 100 184 130 180 176L146 188C150 140 158 100 168 63Z", INK, .8, RED, .45)
path("M196 62L226 65C222 100 214 130 212 164L180 176C184 130 196 100 196 62Z", INK, .8, BLUE, .4)
path("M178 208C200 196 214 190 232 186L238 200C216 206 200 212 184 220Z", INK, .8, GREEN, .7)
path("M334 128C348 150 353 170 352 192C352 204 350 214 346 222C334 210 330 150 334 128Z", INK, .8, OCHRE, .7)
path("M196 62C196 100 184 130 180 176", INK, 2.5)
path("M104 224C130 196 200 190 262 162", INK, 2.5)
path("M116 176C128 166 142 166 146 188C132 200 118 200 112 204C108 194 108 184 116 176Z", INK, 1, "none", 1, ' stroke-dasharray="4 3"')
path("M244 184C262 172 282 176 284 192C280 208 256 212 246 202Z", INK, 1, "none", 1, ' stroke-dasharray="4 3"')
text(76, 144, "prefrontal", extra=S)
text(272, 124, "posterior", extra=S)
text(272, 138, "parietal", extra=S)
text(218, 242, "temporal lobe", extra=S)
text(196, 38, "central sulcus", extra=S)
for x1, y1, x2, y2, tx, ty, s, col, anc in [
        (170, 80, 104, 56, 98, 50, "primary motor", RED, "middle"),
        (214, 80, 288, 56, 304, 50, "primary somatosensory", BLUE, "middle"),
        (190, 212, 136, 294, 130, 308, "primary auditory", GREEN, "middle"),
        (346, 206, 356, 262, 350, 276, "primary visual", OCHRE, "middle"),
        (122, 194, 34, 266, 4, 280, "Broca", INK, "start"),
        (270, 204, 276, 294, 252, 308, "Wernicke", INK, "start")]:
    path(f"M{x1} {y1}L{x2} {y2}", INK, .7)
    text(tx, ty, s, anc, f' fill="{col}"' + S)
text(4, 90, "front", "start", ' font-style="italic"')
text(180, 340, "dashed: classical language regions", extra=S)

# ---- layers
raw = {"I": 7.5, "II": 5.6, "III": 20.8, "IV": 5.5, "V": 14.8, "VI": 17.8}
tot = sum(raw.values())
X, WID, TOP, HT = 404, 86, 50, 300
text(530, 20, "Six layers, thickness to scale", extra=B)
text(X, 42, "surface", "start", S)
cols = dict(zip(raw, [INK, OCHRE, OCHRE, BLUE, RED, GREEN]))
y, mid = TOP, {}
for k, v in raw.items():
    h = HT * v / tot
    out.append(f'<rect x="{X}" y="{y:.0f}" width="{WID}" height="{h:.0f}" fill="{cols[k]}" fill-opacity=".22" stroke="{INK}" stroke-width=".7"/>')
    mid[k] = y + h / 2
    text(X - 8, round(mid[k]) + 4, k, "end", B)
    y += h
# cells: size suggests the size of the pyramidal cell body
for k, n, s in [("II", 5, 3), ("III", 4, 6), ("V", 3, 10), ("VI", 5, 4)]:
    for i in range(n):
        cx, cy = X + round((i + .5) * WID / n), round(mid[k] + (6 if i % 2 else -4) * (k != "II"))
        out.append(f'<path d="M{cx} {cy - s}L{cx + s} {cy + s}H{cx - s}Z" fill="{INK}"/>')
for i in range(8):
    out.append(f'<circle cx="{X + 6 + round(i * 10.5)}" cy="{round(mid["IV"]) + (4 if i % 2 else -4)}" r="2.5" fill="{INK}"/>')
text(X, 366, "white matter", "start", S)


def arrow(k, dy, label, col, inward=False):
    a = round(mid[k]) + dy
    x0, x1 = X + WID + 4, X + WID + 34
    tip = f"M{x0 + 7} {a - 5}L{x0} {a}L{x0 + 7} {a + 5}" if inward else f"M{x1 - 7} {a - 5}L{x1} {a}L{x1 - 7} {a + 5}"
    path(f"M{x0} {a}H{x1}{tip}", col, 2)
    for i, s in enumerate(label):
        text(x1 + 6, a + 4 + 14 * i - 7 * (len(label) - 1), s, "start", f' fill="{col}"' + S)


arrow("I", 0, ["few cells, many fibres"], INK, True)
arrow("III", 0, ["out: other cortical areas"], OCHRE)
arrow("IV", 0, ["in: thalamus"], BLUE, True)
arrow("V", 0, ["out: cord, brainstem,", "basal ganglia"], RED)
arrow("VI", 0, ["out: thalamus"], GREEN)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
