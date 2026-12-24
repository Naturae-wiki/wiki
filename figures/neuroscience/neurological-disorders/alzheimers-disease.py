"""Where the two deposits of Alzheimer's disease lie, and a toy balance of amyloid production and clearance.

Left: schematic, after the descriptions in Marttinen et al. 2018 (doi 10.3389/fnins.2018.00963); not to scale.
Right: steady level A/A0 = p/c with clearance c = 1 - 0.01 (age - 50) and production p = 0.6, 1, 1.5;
a deposition threshold of 1.3 is assumed. All model values are illustrative.
Used by content/neuroscience/neurological-disorders/alzheimers-disease.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 360
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">']


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


def path(d, c=INK, w=2, extra=""):
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"{extra}/>')


B = ' font-weight="bold" font-size="12"'
# --- left: a neuron, a plaque, a tangle ---
text(10, 18, "Two deposits, two places", extra=B)
CELL = ' fill="#f4efe6"'
o.append(f'<path d="M70 150C40 130 40 100 30 70M70 150C80 120 85 100 95 75" fill="none" stroke="{INK}" stroke-width="8"/>')
o.append('<path d="M70 150C40 130 40 100 30 70M70 150C80 120 85 100 95 75" fill="none" stroke="#f4efe6" stroke-width="5.5"/>')
o.append(f'<path d="M92 176H292" stroke="{INK}" stroke-width="10"/><path d="M92 176H292" stroke="#f4efe6" stroke-width="7.5"/>')
o.append(f'<circle cx="70" cy="176" r="34" fill="#f4efe6" stroke="{INK}" stroke-width="1.3"/>')
o.append(f'<circle cx="62" cy="166" r="11" fill="#fff" stroke="{INK}"/>')
path("M58 192C66 180 74 200 82 186M62 198C72 188 80 202 90 188M80 178C88 170 92 184 98 176", RED, 2.4)
path("M130 177C140 172 146 181 156 176M170 177C180 172 186 181 196 176", RED, 2.2)
# synapse with the next cell
o.append(f'<path d="M286 164Q304 176 286 188Z" fill="#f4efe6" stroke="{INK}" stroke-width="1.3"/>')
path("M304 160V192", INK, 4)
path("M306 176H322", INK, 6)
# plaque
PX, PY = 224, 92
for k in range(14):
    a = 2 * pi * k / 14
    path(f"M{PX} {PY}L{round(PX + 27 * cos(a))} {round(PY + 27 * sin(a))}", OCHRE, 2.4)
o.append(f'<circle cx="{PX}" cy="{PY}" r="11" fill="{OCHRE}"/>')
for x, y in ((262, 118), (272, 134), (254, 138), (268, 150), (284, 142)):
    o.append(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{OCHRE}"/>')
text(224, 40, "plaque of amyloid-β,", "middle", OCHRE)
text(224, 54, "outside the cells", "middle", OCHRE)
text(292, 112, "oligomers", "middle", OCHRE)
text(70, 236, "tangle of tau,", "middle", RED)
text(70, 250, "inside the cell", "middle", RED)
path("M70 224V202", RED, 1)
text(178, 206, "tau also in the axon", "middle", RED)
text(304, 216, "synapse:", "middle")
text(304, 230, "lost first", "middle")
for i, s in enumerate(("Order in the amyloid hypothesis:", "more amyloid-β → tau altered, synapses disturbed", "→ synapses lost, later cells → memory fails")):
    text(10, 290 + 16 * i, s, extra=' font-weight="bold"' if i == 0 else "")
# --- right: level against age ---
X0, Y0, PW, PH = 400, 300, 200, 220
text(370, 18, "Toy model: production and clearance", extra=B)
text(370, 40, "steady level of amyloid-β (1 = normal at 50)")
X = lambda a: round(X0 + PW * (a - 50) / 40)
Y = lambda v: round(Y0 - PH * v / 2.5)
path(f"M{X0} {Y(2.5)}V{Y0}H{X0 + PW}", INK, 1.2)
for v in (0, 1, 2):
    path(f"M{X0 - 4} {Y(v)}H{X0}", INK, 1.2)
    text(X0 - 8, Y(v) + 4, v, "end")
for a in range(50, 91, 10):
    path(f"M{X(a)} {Y0}V{Y0 + 4}", INK, 1.2)
    text(X(a), Y0 + 18, a, "middle")
text(X0 + PW // 2, Y0 + 36, "age (years)", "middle")
T = 1.3
path(f"M{X0} {Y(T)}H{X0 + PW}", INK, 1.2, ' stroke-dasharray="4 3"')
text(X0 + 4, Y(T) - 5, "deposits form")
for p, c, dash, lab in ((1.5, RED, "", "1.5 ×"), (1, BLUE, ' stroke-dasharray="9 4"', "1 ×"), (0.6, GREEN, ' stroke-dasharray="2 4"', "0.6 ×")):
    path("M" + "L".join(f"{X(a)} {Y(p / (1 - 0.01 * (a - 50)))}" for a in range(50, 91, 4)), c, 2.4, dash)
    text(X0 + PW + 6, Y(p / 0.6) + 4, lab, c=c)
    print(p, "crosses at age", round(50 + 100 * (1 - p / T), 1), "level at 90:", round(p / 0.6, 2))
text(X0 + PW + 6, Y(2.5) - 12, "production", "start")
A = round(X0 + PW * (100 * (1 - 1 / T)) / 40)
o.append(f'<circle cx="{A}" cy="{Y(T)}" r="4" fill="#fff" stroke="{BLUE}" stroke-width="2"/>')
text(A + 4, Y(T) + 18, "age 73", c=BLUE)
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n")
