"""Left: equilibrium accumulation of auxin (IAA) in a cell when only the neutral acid crosses the
membrane, against wall pH (cytosol pH 7.0, pKa 4.8). Right: polar transport down a file of cells.
Used by botany/plant-physiology/plant-hormones."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

PKA, PH_IN = 4.8, 7.0


def ratio(ph_out):
    """Total auxin inside / outside at equilibrium of the neutral form."""
    return (1 + 10 ** (PH_IN - PKA)) / (1 + 10 ** (ph_out - PKA))


fig = Svg(660, 400, font=14)
X = lambda ph: 64 + (ph - 4.5) / 2.5 * 270
Y = lambda r: 330 - r / 120 * 270
fig.text(199, 24, "Accumulation in the cell", 15, weight="bold")
fig.line(64, 330, 334, 330)
fig.line(64, 330, 64, 60)
for k in range(6):
    ph = 4.5 + 0.5 * k
    fig.line(X(ph), 330, X(ph), 335)
    fig.text(X(ph), 351, f"{ph:.1f}", 13)
for r in range(0, 121, 20):
    fig.line(59, Y(r), 64, Y(r))
    fig.text(54, Y(r) + 5, str(r), 13, anchor="end")
fig.text(199, 376, "pH of the cell wall", 14)
fig.text(72, 52, "auxin inside / auxin outside", 14, anchor="start")
fig.path([(X(4.5 + 2.5 * i / 70), Y(ratio(4.5 + 2.5 * i / 70))) for i in range(71)], BLUE, 2.6)
r = ratio(5.5)
print(r, ratio(6.0), ratio(7.0), 1 / (1 + 10 ** 0.7), 1 / (1 + 10 ** 2.2))
fig.line(X(5.5), 330, X(5.5), Y(r), "#8a8378", 1.2, "4 4")
fig.circle(X(5.5), Y(r), 5, RED, RED)
fig.text(X(5.5) + 12, Y(r) - 12, f"pH 5.5: ratio {r:.0f}", 14, RED, "start")
fig.circle(X(7), Y(1), 5, "#fbf8f2", RED, 2)
fig.text(X(7), Y(1) - 14, "equal pH: 1", 14, RED, "end")

fig.text(510, 24, "Polar transport", 15, weight="bold")
XL, W, HC = 400, 120, 92
for k in range(3):
    y = 44 + k * 116
    fig.rect(XL, y, W, HC, "#e3ecd8", GREEN, 2, rx=6)
    fig.text(XL + W / 2, y + 38, "IAA^–", 15, BLUE, weight="bold")
    fig.text(XL + W / 2, y + 62, "pH 7.0", 13)
    for dx in (26, 94):
        fig.rect(XL + dx - 7, y + HC - 7, 14, 13, OCHRE, INK, 1.2)
for k in range(2):
    fig.arrow(XL + W / 2, 124 + 116 * k, XL + W / 2, 177 + 116 * k, RED, 2.4)
fig.arrow(XL + W / 2, 364, XL + W / 2, 394, RED, 2.4)
fig.text(534, 82, "trapped anion", 14, BLUE, "start")
fig.text(534, 134, "PIN carriers", 14, OCHRE, "start")
fig.text(534, 151, "let IAA^– out", 14, OCHRE, "start")
fig.line(530, 134, XL + 103, 136, "#8a8378", 1)
fig.text(534, 250, "wall, pH 5.5:", 14, INK, "start")
fig.text(534, 268, "part is neutral", 14, INK, "start")
fig.text(534, 286, "and enters", 14, INK, "start")
fig.line(530, 263, XL + 70, 267, "#8a8378", 1)
fig.save(__file__)
