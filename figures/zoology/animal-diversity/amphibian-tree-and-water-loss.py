"""Left: time tree from lobe-finned fishes to the living tetrapods, with three Devonian fossils.
Right: hourly evaporative water loss of an amphibian with wet skin, as a share of body mass, against mass,
for three relative humidities at 20 C (diffusion through a 3 mm layer of still air, two thirds of skin exposed).

Used by content/zoology/animal-diversity/amphibians.md
"""
import sys
from math import log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 400, font=13)
# --- time tree; molecular dates from Delsuc et al. 2018 (LN clock)
T0, A, W = 395, 24, 196


def tx(ma):
    return A + (T0 - ma) / T0 * W


fig.text(150, 24, "Tetrapods in time", 14, weight="bold")
for y, name in [(205, "caecilians"), (245, "salamanders"), (285, "frogs"), (325, "amniotes")]:
    fig.text(tx(0) + 5, y + 5, name, anchor="start")
fig.path([(tx(0), 245), (tx(232), 245), (tx(232), 285), (tx(0), 285)], INK, 2)
fig.path([(tx(0), 205), (tx(326), 205), (tx(326), 265), (tx(232), 265)], INK, 2)
fig.path([(tx(326), 235), (tx(349), 235), (tx(349), 325), (tx(0), 325)], INK, 2)
fig.line(tx(390), 280, tx(349), 280, INK, 2)
for ma, y, name, what in [(375, 80, "Tiktaalik", "fins"), (365, 115, "Acanthostega", "limbs"),
                          (365, 150, "Ichthyostega", "limbs")]:
    fig.circle(tx(ma), y, 4.5, fill=RED, stroke=RED)
    fig.text(tx(ma) + 11, y + 5, name, anchor="start", color=RED, italic=True)
    fig.text(tx(ma) + 101, y + 5, what, anchor="start", color=RED)
fig.text(A, 56, "Devonian fossils", anchor="start", color=RED)
fig.line(tx(395), 348, tx(0), 348, INK, 1.2)
for ma in (300, 200, 100, 0):
    fig.line(tx(ma), 348, tx(ma), 353, INK, 1.2)
    fig.text(tx(ma), 368, str(ma))
fig.text(tx(200), 389, "age (Ma)")

# --- water loss
D, CS, LAYER = 2.5e-5, 17.3, 3e-3  # m2/s, g/m3 at 20 C, m


def loss(m, rh):
    flux = D * CS * (1 - rh) / LAYER            # g m-2 s-1
    area = 10 * m ** (2 / 3) * 1e-4 * 2 / 3     # m2 exposed
    return 100 * flux * area * 3600 / m         # % of body mass per hour


L, R, T, B = 380, 640, 50, 330


def px(m):
    return L + log10(m) / 3 * (R - L)


def py(v):
    return B - v / 18 * (B - T)


fig.text(510, 24, "Water loss (% of mass per hour)", 14, weight="bold")
fig.rect(L, T, R - L, B - T, width=1.2)
for m in (1, 10, 100, 1000):
    fig.line(px(m), B, px(m), B + 5, width=1.2)
    fig.text(px(m), B + 20, str(m))
for v in (0, 5, 10, 15):
    fig.line(L - 5, py(v), L, py(v), width=1.2)
    fig.text(L - 9, py(v) + 4.5, str(v), anchor="end")
fig.text(510, 372, "body mass (g)")
for rh, col, dash in [(0.5, RED, None), (0.8, OCHRE, "8 5"), (0.95, BLUE, "2 5")]:
    fig.path([(px(10 ** (i / 20)), py(loss(10 ** (i / 20), rh))) for i in range(61)], col, 2.6, dash)
fig.circle(px(30), py(loss(30, 0.5)), 5, fill=RED, stroke=RED)
for y, col, dash, s in [(80, RED, None, "50% humidity"), (102, OCHRE, "8 5", "80%"), (124, BLUE, "2 5", "95%")]:
    fig.line(500, y, 535, y, col, 2.6, dash)
    fig.text(542, y + 5, s, anchor="start")
fig.save(__file__)
print([round(loss(m, r), 2) for m in (3, 30, 300) for r in (.5, .8, .95)])
