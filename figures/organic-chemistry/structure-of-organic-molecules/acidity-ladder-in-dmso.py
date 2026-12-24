"""Measured acid exponents in dimethyl sulfoxide (DMSO), one column for each factor that stabilises the anion.
Used by organic-chemistry/structure-of-organic-molecules/acidity-of-organic-compounds."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 470)
TOP, BOTTOM, LOW, HIGH = 78, 425, 8, 62


def Y(pk):
    return BOTTOM - (pk - LOW) / (HIGH - LOW) * (BOTTOM - TOP)


COLUMNS = [
    ("atom", "that is charged", RED,
     [("methane, C–H", 56), ("ammonia, N–H", 41), ("ethanol, O–H", 29.8)]),
    ("hybridisation", "of the C–H carbon", BLUE,
     [("cyclohexane, sp^3", 60), ("benzene, sp^2", 49), ("phenylacetylene, sp", 28.8)]),
    ("resonance", "in the anion", GREEN,
     [("toluene", 43), ("acetone", 26.5), ("nitromethane", 17.2), ("acetylacetone", 13.3)]),
    ("two special cases", "aromatic, two O", OCHRE,
     [("propene", 44), ("cyclopentadiene", 18.0), ("ethanoic acid", 12.6)]),
]
fig.line(48, TOP - 6, 48, BOTTOM)
for v in range(10, 61, 10):
    fig.line(43, Y(v), 48, Y(v))
    fig.text(39, Y(v) + 5, str(v), 13, anchor="end")
fig.text(12, 24, "pK_a in", 13, anchor="start")
fig.text(12, 42, "DMSO", 13, anchor="start")
for n, (head, sub, color, acids) in enumerate(COLUMNS):
    x = 128 + 150 * n
    fig.text(x, 24, head, 15, color, weight="bold")
    fig.text(x, 42, sub, 13, color)
    ys = [Y(v) for _, v in acids]
    fig.line(x - 58, ys[0], x - 58, ys[1] if n == 3 else ys[-1], color, 1.2, "3 4")
    for (name, v), y in zip(acids, ys):
        fig.line(x - 64, y, x - 40, y, color, 4)
        shown = f"~{v}" if v in (60, 56, 49, 44, 43, 41) else f"{v:.1f}"
        y += {"nitromethane": -8, "acetylacetone": 5}.get(name, 0)   # keep the labels apart
        fig.text(x - 34, y - 1, name, 13, anchor="start")
        fig.text(x - 34, y + 13, shown, 13, color, "start", weight="bold")
fig.text(330, 454, "lower on the scale = stronger acid = anion more stable relative to the acid", 13, italic=True)
fig.save(__file__)
