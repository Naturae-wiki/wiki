"""Top: appendages of a spider, a centipede, a crayfish and an insect, aligned segment by segment from the
first limb-bearing segment, with thick lines between tagmata. Bottom left: the cuticle through a moult
(schematic). Bottom right: hard parts grow in steps by the factor exp(1.72 / 3) = 1.77 per moult, the value for
the caterpillar Manduca sexta at 25 degrees C (mass factor exp(1.72)), against the cube root of body mass.

Used by content/zoology/animal-diversity/arthropods.md
"""
import sys
from math import exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE, PAPER

fig = Svg(660, 500, font=13)
fig.text(330, 20, "The same series of segments, different limbs", 14, weight="bold")
W, X0 = 26, 100
FILL = {"feed": "#E6C3BA", "sense": "#C9DCE8", "leg": "#E3C9A0", "other": "#DDE5CF", "none": PAPER}
ROWS = [
    ("Spider", ["Ch", "Pp"] + ["L"] * 4 + ["", "", "", "S", "S"] + [""] * 7, [6]),
    ("Centipede", ["A", "", "J", "J", "J", "V"] + ["L"] * 15, [5]),
    ("Crayfish", ["A", "A", "J", "J", "J", "J", "J", "J"] + ["L"] * 5 + ["S"] * 6, [13]),
    ("Insect", ["A", "", "J", "J", "J"] + ["L"] * 3 + [""] * 11, [5, 8]),
]
KIND = {"Ch": "feed", "J": "feed", "V": "feed", "Pp": "sense", "A": "sense", "L": "leg", "S": "other", "": "none"}
for r, (name, cells, cuts) in enumerate(ROWS):
    y = 36 + 36 * r
    fig.text(8, y + 18, name, anchor="start", weight="bold")
    for kind in FILL:                                  # one path per colour keeps the file small
        idx = [k for k, c in enumerate(cells) if KIND[c] == kind]
        if idx:
            d = "".join(f"M{X0 + W * k:g},{y}h{W}v26h-{W}z" for k in idx)
            fig.raw(f'<path d="{d}" fill="{FILL[kind]}" stroke="{INK}" stroke-width="0.8"/>')
    letters = "".join(f'<text x="{X0 + W * k + W // 2}" y="{y + 18}">{c}</text>' for k, c in enumerate(cells) if c)
    fig.raw(f'<g font-size="13" text-anchor="middle" fill="{INK}">{letters}</g>')
    for c in cuts:
        fig.line(X0 + W * c, y - 4, X0 + W * c, y + 30, width=4)
fig.text(8, 200, "Ch chelicera, Pp pedipalp, A antenna, J jaw or other mouthpart, V venom claw, L walking leg,", anchor="start")
fig.text(8, 220, "S swimming limb, tail fan or spinneret. Blank: no limb in the adult. Thick line: border of a tagma.", anchor="start")

fig.text(175, 256, "One moult, seen in the cuticle", 14, weight="bold")
labels = [("1", "between", "moults"), ("2", "old layer", "loosens"), ("3", "new one", "forms"), ("4", "shed, then", "expands")]
for k, (n, a, b) in enumerate(labels):
    x = 12 + 86 * k
    fig.rect(x, 372, 68, 24, fill="#E6CFC8", width=1)                      # epidermis
    if k == 0:
        fig.rect(x, 340, 68, 32, fill=OCHRE, width=1)
    elif k == 1:
        fig.rect(x, 324, 68, 32, fill=OCHRE, width=1)
    elif k == 2:
        fig.rect(x, 326, 68, 14, fill=OCHRE, width=1)
        fig.path([(x + 68 * i / 8, 367 + (4 if i % 2 else -4)) for i in range(9)], BLUE, 4)
    else:
        fig.path([(x + 4, 316), (x + 24, 300), (x + 48, 306), (x + 64, 290)], OCHRE, 6)
        fig.rect(x - 4, 358, 80, 14, fill="#BFD3E0", stroke=BLUE, width=1.6)
        fig.rect(x - 4, 372, 80, 24, fill="#E6CFC8", width=1)
    fig.text(x + 34, 416, n, weight="bold")
    fig.text(x + 34, 433, a)
    fig.text(x + 34, 449, b)
fig.text(12, 480, "brown: old cuticle; blue: new cuticle; pink: epidermis", anchor="start")

F = exp(1.72 / 3)
x0, x1, yb, yt = 425, 645, 440, 285
X = lambda t: x0 + (x1 - x0) * t / 5
Y = lambda v: yb - (yb - yt) * v / 18
fig.text(530, 256, "Size, relative to the start", 14, weight="bold")
fig.line(x0, yb, x1, yb)
fig.line(x0, yb, x0, yt)
for v in (0, 5, 10, 15):
    fig.line(x0 - 5, Y(v), x0, Y(v))
    fig.text(x0 - 9, Y(v) + 5, str(v), anchor="end")
for t in range(1, 5):
    fig.line(X(t), yb, X(t), yb + 5)
    fig.text(X(t), yb + 19, str(t))
fig.text(535, 480, "number of moults")
fig.path([(X(5 * k / 60), Y(F ** (5 * k / 60))) for k in range(61)], BLUE, 2, dash="5 4")
fig.path([p for k in range(5) for p in ((X(k), Y(F ** k)), (X(k + 1), Y(F ** k)))], RED, 2.4)
fig.text(436, 300, "dashed: cube root", color=BLUE, anchor="start")
fig.text(436, 316, "of body mass", color=BLUE, anchor="start")
fig.text(436, 344, "solid: hard parts", color=RED, anchor="start")
fig.save(__file__)
