"""A plant cell in section (wall, plasma membrane, cytoplasm, tonoplast, vacuole) and the computed
balance of water uptake and wall yielding that sets turgor and growth rate.
Used by botany/plant-structure/plant-cell-wall-and-vacuole."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 390, font=13)
T = fig.text

# left: cell in section
T(150, 24, "A turgid cell (not to scale)", 14, weight="bold")
fig.rect(18, 48, 184, 300, "#c9b98f", OCHRE, 3, 10)        # middle lamella outline + wall
fig.rect(32, 62, 156, 272, "#dfe8cf", GREEN, 2, 8)         # membrane + cytoplasm
fig.rect(48, 78, 124, 240, "#dbe7ef", BLUE, 2, 14)         # tonoplast + vacuole
for x1, y1, x2, y2 in ((110, 130, 110, 84), (110, 266, 110, 312), (84, 198, 54, 198), (136, 198, 166, 198)):
    fig.arrow(x1, y1, x2, y2, RED, 2.4)
T(110, 194, "turgor", 13, RED)
T(110, 211, "P", 14, RED, italic=True)
for y, x, s, c in ((56, 200, "middle lamella", OCHRE), (90, 195, "primary wall", INK),
                   (130, 188, "plasma membrane", GREEN), (170, 180, "cytoplasm", INK),
                   (240, 172, "tonoplast", BLUE), (290, 150, "vacuole", BLUE)):
    fig.line(x, y, 222, y, INK, 1)
    fig.circle(x, y, 2, INK, INK)
    T(226, y + 4.5, s, 13, c, "start")
T(110, 372, "wall tension balances the pressure", 13)

# right: Lockhart balance
L, Y, D = 2.0, 0.4, 0.7
X = lambda p: 398 + (p - 0.3) / 0.5 * 242
Z = lambda r: 320 - r / 0.16 * 240
T(520, 24, "What sets the growth rate", 14, weight="bold")
fig.line(X(.3), Z(0), X(.8), Z(0))
fig.line(X(.3), Z(0), X(.3), Z(.16))
for i in range(3, 9):
    fig.line(X(i / 10), Z(0), X(i / 10), Z(0) + 5)
    T(X(i / 10), Z(0) + 19, f"{i / 10:.1f}")
for r in (0, .05, .1, .15):
    fig.line(X(.3) - 5, Z(r), X(.3), Z(r))
    T(X(.3) - 8, Z(r) + 4.5, f"{r:g}", anchor="end")
T(519, 360, "turgor P (MPa)")
T(X(.3) - 30, 62, "growth rate (per hour)", anchor="start")
fig.path([(X(D - .16 / L), Z(.16)), (X(D), Z(0))], BLUE, 2.4)
T(X(.61), Z(.148), "water uptake", color=BLUE, anchor="end")
for phi, dash, c in ((.2, None, INK), (.4, "7 4", RED)):
    fig.path([(X(Y), Z(0)), (X(.8), Z(phi * (.8 - Y)))], c, 2.2, dash)
    P = (L * D + phi * Y) / (L + phi)
    fig.circle(X(P), Z(phi * (P - Y)), 5, c, c)
T(X(.51), Z(.056), "loosened wall", color=RED, anchor="end")
T(X(.545), Z(.014), "stiffer wall", anchor="start")
T(X(.4), Z(.018), "Y")
fig.save(__file__)
