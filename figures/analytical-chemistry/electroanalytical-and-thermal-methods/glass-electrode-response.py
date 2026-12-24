"""Left: scheme of a pH cell (glass electrode, reference electrode, voltmeter). Right: response of a glass electrode
relative to pH 8 at 25 °C, E = s log10(aH + K aNa), for K = 1e-12 and sodium activities 0, 0.1 and 1.

Used by content/analytical-chemistry/electroanalytical-and-thermal-methods/potentiometry-and-ion-selective-electrodes.md
"""
import sys
from math import log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

GREY = "#9b9488"
fig = Svg(660, 350, 13)
# scheme
fig.path([(60, 190), (60, 320), (270, 320), (270, 190)], INK, 2)
fig.line(61, 210, 269, 210, BLUE, 1.2, "5 4")
fig.text(165, 312, "sample", 13, BLUE)
fig.path([(92, 90), (92, 258), (97, 272), (110, 278), (123, 272), (128, 258), (128, 90)], INK, 2)
fig.path([(202, 90), (202, 270), (238, 270), (238, 90)], INK, 2)
fig.rect(212, 265, 16, 10, fill=GREY, stroke=INK, width=1)
for x in (110, 220):
    fig.line(x, 48, x, 235, INK, 2)
    fig.line(x, 180, x, 235, GREY, 7)
fig.line(110, 48, 148, 48)
fig.line(182, 48, 220, 48)
fig.circle(165, 48, 17)
fig.text(165, 53, "V", 15)
fig.text(84, 118, "glass", 13, anchor="end")
fig.text(84, 134, "electrode", 13, anchor="end")
fig.text(246, 118, "reference", 13, anchor="start")
fig.text(246, 134, "electrode", 13, anchor="start")
fig.text(165, 170, "Ag/AgCl", 13)
fig.line(141, 175, 116, 192, INK, 1)
fig.line(189, 175, 214, 192, INK, 1)
fig.text(165, 256, "porous", 13)
fig.text(165, 272, "plug", 13)
fig.line(186, 264, 210, 270, INK, 1)
fig.text(26, 262, "glass", 13)
fig.text(26, 278, "bulb", 13)
fig.line(44, 268, 95, 268, INK, 1)
# response
s = 8.314462618 * 298.15 / 96485.33212 * 2.302585093 * 1000
X, W, Y, H = 402, 225, 45, 245


def p(ph, na):
    e = s * (log10(10 ** -ph + 1e-12 * na) + 8)
    return X + W * (ph - 8) / 6, Y + H * -e / 360


fig.line(X, Y, X, Y + H)
fig.line(X, Y + H, X + W, Y + H)
for ph in range(8, 15):
    x = X + W * (ph - 8) / 6
    fig.line(x, Y + H, x, Y + H + 5)
    fig.text(x, Y + H + 20, str(ph), 13)
for e in (0, 100, 200, 300):
    y = Y + H * e / 360
    fig.line(X - 5, y, X, y)
    fig.text(X - 8, y + 5, f"−{e}" if e else "0", 13, anchor="end")
fig.text(X + W / 2, 335, "pH of the solution", 13)
fig.text(X - 40, 25, "E − E(pH 8) / mV", 13, anchor="start")
for na, col, dash in ((0, INK, None), (0.1, BLUE, "8 4"), (1, RED, "2 4")):
    fig.path([p(8 + 6 * i / 60, na) for i in range(61)], col, 2.2, dash)
fig.text(X + W, p(14, 1)[1] - 24, "Na^+ activity 1", 13, RED, "end")
fig.text(X + W + 4, p(14, .1)[1] - 10, "0.1", 13, BLUE, "end")
fig.text(X + 118, 252, "ideal: no Na^+", 13, INK, "end")
fig.save(__file__)
