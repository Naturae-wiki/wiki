"""Geological time scale: the whole history of the Earth and the Phanerozoic, each on a linear scale.

Used by content/evolutionary-biology/history-of-life/geological-time-scale.md. Boundary ages in Ma
(International Chronostratigraphic Chart, rounded); every position is computed from the age.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

TOP, H = 62, 440
EARTH, PHAN = 4567, 538.8
fig = Svg(660, 530, font=13)
fig.text(130, 22, "Whole history (Ma)", 14, weight="bold")
fig.text(480, 22, "Phanerozoic, enlarged (Ma)", 14, weight="bold")
fig.text(130, 42, "present at the top")
fig.text(480, 42, "%.1f times the scale on the left" % (EARTH / PHAN))


def y1(a):
    return TOP + H * a / EARTH


def y2(a):
    return TOP + H * a / PHAN


# left column: eons
X, W = 85, 100
for name, start, end, col in [("Phanerozoic", PHAN, 0, "#d9e4d0"), ("Proterozoic", 2500, PHAN, "#f0dfc2"),
                              ("Archaean", 4031, 2500, "#ecd3cd"), ("Hadean", EARTH, 4031, "#ddd8d2")]:
    fig.rect(X, y1(end), W, y1(start) - y1(end), fill=col)
    fig.text(X + W / 2, (y1(start) + y1(end)) / 2 + 5, name)
    fig.text(X - 6, y1(start) + 4, "%.0f" % start, anchor="end")
fig.text(X - 6, TOP + 4, "0", anchor="end")
# events beside the left column, on the scale
for age, a, b in [(2400, "oxygen", "rises"), (3500, "early", "microbial mats")]:
    fig.circle(X + W, y1(age), 4, fill=RED, stroke=RED)
    fig.text(X + W + 9, y1(age) + 1, a, anchor="start", color=RED)
    fig.text(X + W + 9, y1(age) + 16, b, anchor="start", color=RED)

# right column: eras and periods
XE, WE, XP, WP = 345, 90, 435, 110
for x, a, b in ((X + W, 0, 0), (X + W, PHAN, PHAN)):
    fig.line(x + 2, y1(a), XE - 2, y2(b), width=1, dash="4 4")
for name, start, end, col in [("Cenozoic", 66, 0, "#f7efc9"), ("Mesozoic", 251.9, 66, "#d3e2ec"),
                              ("Palaeozoic", PHAN, 251.9, "#d9e4d0")]:
    fig.rect(XE, y2(end), WE, y2(start) - y2(end), fill=col)
    fig.text(XE + WE / 2, (y2(start) + y2(end)) / 2 + 5, name)
PERIODS = [("Neogene", 23.0), ("Palaeogene", 66.0), ("Cretaceous", 143.1), ("Jurassic", 201.4),
           ("Triassic", 251.9), ("Permian", 298.9), ("Carboniferous", 358.9), ("Devonian", 419.6),
           ("Silurian", 443.1), ("Ordovician", 486.9), ("Cambrian", 538.8)]
end = 2.6
fig.rect(XP, y2(0), WP, y2(end) - y2(0), fill=INK)
fig.text(XP + WP / 2, y2(0) - 5, "Quaternary (2.6)")
for name, start in PERIODS:
    fig.rect(XP, y2(end), WP, y2(start) - y2(end), fill="#fffdf8")
    fig.text(XP + WP / 2, (y2(start) + y2(end)) / 2 + 5, name)
    fig.text(XP + WP + 8, y2(start) + 5, "%.1f" % start, anchor="start")
    end = start
# five mass extinctions
for age in (443.1, 372, 251.9, 201.4, 66.0):
    y = y2(age)
    fig.arrow(630, y, 595, y, color=RED, width=2)
fig.text(480, 524, "red arrows: the five large mass extinctions", color=RED)
fig.save(__file__)
