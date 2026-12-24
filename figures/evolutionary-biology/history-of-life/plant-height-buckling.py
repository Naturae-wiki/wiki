"""Greatest self-supporting height of a uniform upright cylinder (Greenhill) against its diameter, on log axes:
soft turgid tissue in fresh water and in air, and stiff lignified tissue in air (assumed round values).

Used by content/evolutionary-biology/history-of-life/colonisation-of-land.md
"""
import sys
from math import log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

G = 9.81
def height(E, drho, d):
    return (7.8373 * E * (d / 2) ** 2 / (4 * drho * G)) ** (1 / 3)

fig = Svg(660, 400)
x = lambda mm: 75 + 250 * log10(mm)          # 1 to 100 mm
y = lambda m: 330 - 95 * (log10(m) + 2)      # 0.01 to 10 m
for d in (1, 10, 100):
    fig.line(x(d), 45, x(d), 330, "#d5cdbf", 1)
    fig.text(x(d), 350, str(d), 13)
for h in (0.01, 0.1, 1, 10):
    fig.line(75, y(h), 575, y(h), "#d5cdbf" if h > 0.01 else INK, 1)
    fig.text(68, y(h) + 5, f"{h:g}", 13, anchor="end")
fig.text(20, 25, "greatest height (m)", 13, anchor="start")
fig.text(325, 378, "stem diameter (mm)", 13)
for E, drho, col, dash, lab, at, dy in (
        (1e9, 1050, INK, None, "stiff, in air", 5, -26),
        (1e7, 50, BLUE, "8 4", "", 32, 0),
        (1e7, 1050, RED, "2 4", "soft, in air", 32, 34)):
    fig.path([(x(10 ** (k / 30)), y(height(E, drho, 10 ** (k / 30) / 1000))) for k in range(61)], col, 2.4, dash)
    if lab:
        fig.text(x(at), y(height(E, drho, at / 1000)) + dy, lab, 14, col)
fig.text(582, y(height(1e7, 50, 0.1)) + 2, "soft,", 14, BLUE, "start")
fig.text(582, y(height(1e7, 50, 0.1)) + 19, "in water", 14, BLUE, "start")
fig.circle(x(2), y(height(1e7, 1050, 0.002)), 5, RED, RED)
fig.text(x(2) + 6, y(height(1e7, 1050, 0.002)) + 26, "2 mm: 0.12 m", 13, RED, "start")
fig.save(__file__)
