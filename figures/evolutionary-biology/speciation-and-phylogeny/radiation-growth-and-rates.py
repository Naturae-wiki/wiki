"""Growth of the number of species in a radiation, and average rates of some groups.

Left: species against time on a logarithmic axis, constant net rate ln(15)/3 per Myr and rate falling as the
niches fill, n = K/(1 + (K-1) exp(-r t)), K = 15, r = 1.5 per Myr (illustrative).
Right: average net rate ln(n)/T on a logarithmic axis: mammals (5020 species, 170 Myr), Hawaiian silverswords
(28, at most 6 Myr), Darwin's finches (15, about 3 Myr), Lake Victoria cichlids (500, 200 000 to 15 000 yr).
Used by content/evolutionary-biology/speciation-and-phylogeny/adaptive-radiation.md
"""
import sys
from math import exp, log, log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 350, font=13)
L, T, W, H = 50, 60, 230, 215
px = lambda t: L + W * t / 5
py = lambda n: T + H * (1 - log10(n) / 2)
fig.text(10, 24, "Number of species (log scale)", anchor="start", weight="bold")
fig.line(L, T, L, T + H)
fig.line(L, T + H, L + W, T + H)
for n in (1, 3, 10, 30, 100):
    fig.line(L - 4, py(n), L, py(n))
    fig.text(L - 8, py(n) + 4, str(n), anchor="end")
for t in range(6):
    fig.line(px(t), T + H, px(t), T + H + 4)
    fig.text(px(t), T + H + 19, str(t))
fig.text(L + W / 2, T + H + 40, "time since arrival (Myr)")
r1 = log(15) / 3
ts = [5 * i / 70 for i in range(71)]
fig.line(L, py(15), L + W, py(15), INK, 1, "2 4")
fig.path([(px(t), py(exp(r1 * t))) for t in ts], BLUE, 2.2, "7 4")
fig.path([(px(t), py(15 / (1 + 14 * exp(-1.5 * t)))) for t in ts], RED, 2.4)
fig.text(px(3.1), py(47), "constant rate", anchor="end", color=BLUE)
fig.text(px(2.6), py(5), "rate falls as", anchor="start", color=RED)
fig.text(px(2.6), py(3.7), "niches fill", anchor="start", color=RED)
fig.text(px(0.1), py(17.5), "15 niches", anchor="start")

L2, W2 = 450, 190
qx = lambda r: L2 + W2 * (log10(r) + 2) / 5
fig.text(330, 24, "Average net rate, per Myr (log scale)", anchor="start", weight="bold")
fig.line(L2, T + H, L2 + W2, T + H)
for v, s in ((0.01, "0.01"), (0.1, "0.1"), (1, "1"), (10, "10"), (100, "100"), (1000, "1000")):
    fig.line(qx(v), T, qx(v), T + H, INK, 0.5, "2 5")
    fig.text(qx(v), T + H + 19, s)
rows = [("Mammals", "5020 species", log(5020) / 170, None),
        ("Silverswords", "28 species", log(28) / 6, None),
        ("Darwin's finches", "15 species", log(15) / 3, None),
        ("Victoria cichlids", "500 species", log(500) / 0.2, log(500) / 0.015)]
for i, (a, b, r, r2) in enumerate(rows):
    y = T + 27 + 54 * i
    fig.text(L2 - 10, y - 2, a, anchor="end")
    fig.text(L2 - 10, y + 14, b, anchor="end")
    fig.circle(qx(r), y, 5, fill=RED)
    lab, x = f"{r:.2f}" if r < 1 else f"{r:.0f} to {r2:.0f}", qx(r)
    if r2:
        fig.line(qx(r), y, qx(r2), y, RED, 3)
        fig.circle(qx(r2), y, 5, fill=RED)
        x = (qx(r) + qx(r2)) / 2
    fig.text(x, y - 11, lab, box=True)
fig.save(__file__)
