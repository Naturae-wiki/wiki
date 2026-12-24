"""4-Hydroxy-6-methylheptan-2-one: numbered parent chain and the parts of the name.
Used by organic-chemistry/structure-of-organic-molecules/nomenclature-of-organic-compounds."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 350)
A = [("", -2.6, -0.6), ("", -1.73, -0.1), ("O", -1.73, 0.9), ("", -0.87, -0.6), ("", 0.0, -0.1), ("OH", 0.0, 0.9),
     ("", 0.87, -0.6), ("", 1.73, -0.1), ("", 2.6, -0.6), ("", 1.73, 0.9)]
B = [(0, 1, 1), (1, 2, 2), (1, 3, 1), (3, 4, 1), (4, 5, 1), (4, 6, 1), (6, 7, 1), (7, 8, 1), (7, 9, 1)]
p = fig.molecule(A, B, 330, 100, scale=62, colors={2: RED, 5: BLUE})
chain = [0, 1, 3, 4, 6, 7, 8]
fig.path([p[i] for i in chain], INK, 5)
for n, i in enumerate(chain, 1):
    up = i in (1, 4, 7)
    fig.text(p[i][0] + (0 if up else 0), p[i][1] + 23, str(n), 14, weight="bold")
fig.text(p[2][0] - 14, p[2][1] + 5, "C=O, senior group", 13, RED, "end")
fig.text(p[9][0] + 8, p[9][1] + 5, "methyl", 13, GREEN, "start")
fig.text(p[5][0] + 30, p[5][1] + 5, "hydroxy", 13, BLUE, "start")
fig.text(600, 150, "thick line:", 13, italic=True)
fig.text(600, 166, "parent chain", 13, italic=True)

# the name in blocks: (text, colour, what it says)
blocks = [("4-hydroxy", BLUE, ["OH as a prefix,", "on carbon 4"], 108),
          ("-6-methyl", GREEN, ["CH_3 branch", "on carbon 6"], 104),
          ("hept", INK, ["seven carbons", "in the chain"], 104),
          ("an", OCHRE, ["no C=C", "or C≡C"], 66),
          ("-2-one", RED, ["ketone suffix,", "C=O on carbon 2"], 116)]
gap = 8
x = (660 - sum(b[3] for b in blocks) - gap * (len(blocks) - 1)) / 2
fig.text(330, 208, "4-hydroxy-6-methylheptan-2-one", 18, weight="bold")
for name, col, says, w in blocks:
    fig.rect(x, 226, w, 34, stroke=col, rx=4)
    fig.text(x + w / 2, 249, name, 17, col)
    fig.line(x + w / 2, 262, x + w / 2, 276, col, 1.4)
    for k, t in enumerate(says):
        fig.text(x + w / 2, 292 + 17 * k, t, 13, col)
    x += w + gap
fig.text(330, 338, "prefixes in alphabetical order  →  parent  →  unsaturation  →  one suffix", 13, italic=True)
fig.save(__file__)
