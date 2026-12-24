"""Energy budget of one trophic level, and the energy and biomass pyramids of one plankton community.

Top: 10 000 kJ/m2/yr of plant production split by consumption, assimilation and production efficiency.
Bottom: production P (0.20 and 0.10 transfer) and standing biomass B = P/(P/B); widths to scale.
Used by: content/ecology/ecosystems-and-biosphere/energy-flow-in-ecosystems.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 470, font=13)
num = lambda v: f"{v:,.0f}".replace(",", "\u2009")

P0, CE, AE, PE = 10000, 0.10, 0.40, 0.40
I = P0 * CE
A = I * AE
P1 = A * PE
fig.text(330, 22, "Budget of the grasshoppers (kJ per m^2 per year)", 14, weight="bold")
boxes = [("plant production", P0, "#dfe8d2"), ("ingested", I, "#f1e4cb"), ("assimilated", A, "#f1e4cb"),
         ("production", P1, "#f1e4cb")]
exits = [("uneaten", P0 - I), ("faeces", I - A), ("respired as heat", A - P1)]
W, GAP = 122, 46
for n, (name, v, fill) in enumerate(boxes):
    x = 17 + n * (W + GAP)
    fig.rect(x, 62, W, 48, fill=fill, rx=5)
    fig.text(x + W / 2, 82, name)
    fig.text(x + W / 2, 101, num(v), weight="bold")
    if n < 3:
        fig.arrow(x + W + 3, 86, x + W + GAP - 3, 86)
        fig.text(x + W + GAP / 2, 54, "×" + f"{[CE, AE, PE][n]:.2f}")
        col = RED if n == 2 else OCHRE
        fig.arrow(x + W / 2, 113, x + W / 2, 146, col, dash="5 3" if n == 2 else None)
        fig.text(x + W / 2, 163, exits[n][0], color=col)
        fig.text(x + W / 2, 181, num(exits[n][1]), color=col)
fig.line(20, 202, 640, 202, width=0.8)

levels = [("phytoplankton", 5000, 200, "#dfe8d2"), ("zooplankton", 1000, 15, "#d6e3ec"), ("small fish", 100, 1, "#f1e4cb")]
fig.text(150, 228, "Energy: upright", 14, weight="bold")
fig.text(150, 247, "production, kJ per m^2 per year")
fig.text(520, 228, "Biomass: here inverted", 14, weight="bold")
fig.text(520, 247, "standing stock, kJ per m^2")
fig.text(335, 247, "P/B per year")
for n, (name, p, pb, fill) in enumerate(levels):
    y = 390 - n * 62
    b = p / pb
    for cx, w, v in ((150, 250 * p / 5000, p), (520, 200 * b / 100, b)):
        fig.rect(cx - w / 2, y, w, 30, fill=fill)
        if w > 45:
            fig.text(cx, y + 20, num(v))
        else:
            fig.text(cx + w / 2 + 8, y + 20, num(v), anchor="start")
    fig.text(335, y + 11, name)
    fig.text(335, y + 29, str(pb), weight="bold")
fig.text(330, 456, "Biomass = production divided by P/B: fast phytoplankton leaves little standing stock", color=BLUE)
fig.save(__file__)
