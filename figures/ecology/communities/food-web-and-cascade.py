"""A five-species food web placed by trophic level, and steady states of a plant-herbivore-predator chain.

Left: trophic levels 1 + sum(diet share x level of food) for invented diets. Right: steady plant and
herbivore biomass against carrying capacity K, with predators (solid) and without (dashed).
Used by: content/ecology/communities/food-webs-and-trophic-cascades.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 400, font=13)

# left: food web
diet = {"zooplankton": {"algae": 1}, "shrimp": {"algae": .4, "zooplankton": .6},
        "smelt": {"zooplankton": .5, "shrimp": .5}, "salmon": {"smelt": 1}}
level = {"algae": 1.0}
for sp, d in diet.items():
    level[sp] = 1 + sum(w * level[f] for f, w in d.items())
xc = {"algae": 170, "zooplankton": 105, "shrimp": 235, "smelt": 165, "salmon": 165}
yy = lambda l: 350 - (l - 1) * 86
fig.text(165, 24, "Who eats whom", 14, weight="bold")
BW, BH = 92, 24
fig.line(36, yy(1), 36, yy(4.45))
for l in (1, 2, 3, 4):
    fig.line(31, yy(l), 36, yy(l))
    fig.text(27, yy(l) + 5, str(l), anchor="end")
fig.text(36, 46, "trophic level", anchor="start")
off = {("algae", "zooplankton"): (-15, 0), ("algae", "shrimp"): (15, 5), ("zooplankton", "shrimp"): (30, -28),
       ("zooplankton", "smelt"): (-8, -25), ("shrimp", "smelt"): (-10, 25)}
for sp, d in diet.items():
    for f, w in d.items():
        dx1, dx2 = off.get((f, sp), (0, 0))
        fig.arrow(xc[f] + dx1, yy(level[f]) - BH / 2 - 1, xc[sp] + dx2, yy(level[sp]) + BH / 2 + 2)
for sp, l in level.items():
    fig.rect(xc[sp] - BW / 2, yy(l) - BH / 2, BW, BH, fill="#dfe8d2" if l == 1 else "#fbf8f2", rx=5)
    fig.text(xc[sp], yy(l) + 5, sp)
    fig.text(xc[sp] + BW / 2 + 5, yy(l) + 5, f"{l:.1f}", anchor="start", weight="bold")

# right: steady states
r, a, e, m, b, e2, mp = 1, .01, .1, .3, .05, .1, .1
V2, H3 = m / (e * a), mp / (e2 * b)
Kp = V2 / (1 - a * H3 / r)                       # predators persist above this K
two = lambda K: (K, 0) if K < V2 else (V2, r / a * (1 - V2 / K))
three = lambda K: two(K) if K < Kp else (K * (1 - a * H3 / r), H3)
X0, W = 400, 236
px = lambda K: X0 + W * K / 1500
fig.text(X0 + W / 2, 24, "Chain with and without predators", 14, weight="bold")
for k, (name, top, ticks, y0) in enumerate([("plants, g/m^2", 1300, (0, 400, 800, 1200), 190),
                                            ("herbivores, g/m^2", 95, (0, 20, 40, 60, 80), 350)]):
    py = lambda v: y0 - 120 * v / top
    fig.line(X0, y0, X0 + W, y0)
    fig.line(X0, y0, X0, y0 - 122)
    fig.text(X0 + 8, y0 - 124, name, anchor="start", color=(GREEN, OCHRE)[k])
    for v in ticks:
        fig.line(X0 - 5, py(v), X0, py(v))
        fig.text(X0 - 9, py(v) + 5, str(v), anchor="end")
    for K in (0, 500, 1000, 1500):
        fig.line(px(K), y0, px(K), y0 + 5)
        if k:
            fig.text(px(K), y0 + 20, str(K))
    c = (GREEN, OCHRE)[k]
    Ks = sorted({V2, Kp, 0} | {25 * i for i in range(61)})
    fig.path([(px(K), py(two(K)[k])) for K in Ks if K >= V2], RED, 2, "6 4")
    fig.path([(px(K), py(three(K)[k])) for K in (0, V2, Kp, 1500)] if k == 0 else
             [(px(K), py(three(K)[k])) for K in Ks], c, 2.4)
    fig.text(px(1490), py((420, 6)[k]) + (0, 0)[k], ("without", "with predators")[k], anchor="end",
             color=(RED, OCHRE)[k])
    fig.text(px((840, 830)[k]), py((880, 72)[k]), ("with predators", "without")[k], anchor="end",
             color=(GREEN, RED)[k])
fig.text(X0 + W / 2, 390, "carrying capacity K of the plants, g/m^2")
fig.save(__file__)
