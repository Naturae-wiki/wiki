"""Chart of the nuclides of the first ten elements that occur in nature, and three chlorine species compared.

Left: neutron number against proton number; full squares are stable nuclides, open squares two radioactive
nuclides found in traces. Right: proton, neutron and electron counts of chlorine-35, chlorine-37 and chloride-37.
Used by content/general-chemistry/atoms-and-amounts/atoms-elements-and-isotopes.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

STABLE = {1: [1, 2], 2: [3, 4], 3: [6, 7], 4: [9], 5: [10, 11], 6: [12, 13], 7: [14, 15],
          8: [16, 17, 18], 9: [19], 10: [20, 21, 22]}          # mass numbers
TRACE = {1: [3], 6: [14]}
SYMBOL = dict(zip(range(1, 11), "H He Li Be B C N O F Ne".split()))

fig = Svg(660, 400, font=13)
S, H = 26, 21.5                                                # width and height of one cell
px = lambda z: 62 + S * (z - 1)
py = lambda n: 326 - H * n

fig.text(192, 22, "Nuclides of the first ten elements", 14, weight="bold")
fig.path([(px(0.5), py(0.5)), (px(11), py(11))], width=1.2, dash="4 4")
fig.text(px(9), py(6.8), "N = Z", 13, box=True)
for table, full in ((STABLE, True), (TRACE, False)):
    for z, masses in table.items():
        for a in masses:
            x, y = px(z), py(a - z)
            fig.rect(x - 11, y - 9, 22, 18, fill=BLUE if full else "#fbf8f2", stroke=BLUE if full else RED)
            fig.text(x, y + 4.5, str(a), 13, "#ffffff" if full else RED)
fig.line(px(0.4), py(-0.75), px(10.6), py(-0.75))
fig.line(px(0.4), py(-0.75), px(0.4), py(12.4))
for z, s in SYMBOL.items():
    fig.text(px(z), py(-1.6), s, 13, weight="bold")
    fig.text(px(z), py(-2.35), str(z), 13)
fig.text(192, 396, "proton number Z", 13)
for n in range(0, 13, 2):
    fig.text(px(0.25), py(n) + 4.5, str(n), 13, anchor="end")
fig.raw('<text x="14" y="170" font-size="13" text-anchor="middle" transform="rotate(-90 14 170)" '
        f'fill="{INK}">neutron number N</text>')
fig.rect(64, 38, 16, 16, fill=BLUE, stroke=BLUE)
fig.text(88, 51, "stable (mass number A inside)", 13, anchor="start")
fig.rect(64, 62, 16, 16, stroke=RED)
fig.text(88, 75, "radioactive, traces", 13, color=RED, anchor="start")

# right: three chlorine species
fig.text(508, 22, "Three species of chlorine", 14, weight="bold")
X = [452, 528, 604]
rows = [("p", 17, 17, 17), ("n", 18, 20, 20), ("e", 17, 17, 18)]
names = ["^{35}Cl", "^{37}Cl", "^{37}Cl^−"]
for x, s in zip(X, names):
    fig.text(x, 62, s, 16, weight="bold")
fig.line(360, 74, 645, 74)
for i, (lab, *vals) in enumerate((("protons", 17, 17, 17), ("neutrons", 18, 20, 20), ("electrons", 17, 17, 18))):
    y = 100 + 30 * i
    fig.text(360, y, lab, 13, anchor="start")
    for k, (x, v) in enumerate(zip(X, vals)):
        changed = k > 0 and v != vals[k - 1]
        fig.text(x, y, str(v), 14, RED if changed else INK, weight="bold" if changed else None)
        if changed:
            fig.rect(x - 15, y - 16, 30, 22, stroke=RED, rx=4)
fig.line(360, 174, 645, 174)
for y, lab, vals in ((198, "mass no.", (35, 37, 37)), (228, "charge", ("0", "0", "−e"))):
    fig.text(360, y, lab, 13, anchor="start")
    for x, v in zip(X, vals):
        fig.text(x, y, str(v), 14)
fig.arrow(X[0], 262, X[1], 262, RED)
fig.text(X[0] + 4, 284, "+2 neutrons:", 13)
fig.text(X[0] + 4, 301, "another isotope", 13)
fig.arrow(X[1], 322, X[2], 322, RED)
fig.text(X[2] - 38, 344, "+1 electron:", 13)
fig.text(X[2] - 38, 361, "an anion", 13)
fig.text(508, 390, "17 protons in every case: chlorine", 13, weight="bold")
fig.save(__file__)
