"""The periodic table as a map of the subshell being filled, from the n + l rule.

Every element is placed by building its configuration with the n + l rule; the cells that carry a
symbol are the elements up to Z = 103 whose measured ground state differs from it (compared with the
configurations of the Python package mendeleev). Used by general-chemistry/atoms-and-amounts/
valence-electrons-and-electron-configurations.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE, PAPER

EXCEPTIONS = {24: "Cr", 29: "Cu", 41: "Nb", 42: "Mo", 44: "Ru", 45: "Rh", 46: "Pd", 47: "Ag", 57: "La", 58: "Ce",
              64: "Gd", 78: "Pt", 79: "Au", 89: "Ac", 90: "Th", 91: "Pa", 92: "U", 93: "Np", 96: "Cm", 103: "Lr"}
ORDER = sorted((n + l, n, l) for n in range(1, 8) for l in range(min(n, 4)))
COLOR = [BLUE, GREEN, OCHRE, RED]
TINT = ["#dfe8ee", "#e6ecdc", "#f3e8d3", "#f0dcd7"]
W, H, X0, Y0 = 32.5, 29, 62, 74

fig = Svg(660, 392)
fig.text(330, 20, "Subshell being filled, period by period", 15, weight="bold")

z = 1
for _, n, l in ORDER:
    size = 4 * l + 2
    if z > 118:
        break
    period = n + (l == 2) + 2 * (l == 3)
    if l == 3:
        x, y = X0 + 2 * W, Y0 + (7.6 + period - 6) * H
    else:
        x, y = X0 + {0: 0, 1: 12, 2: 2}[l] * W, Y0 + (period - 1) * H
    # helium stands with the noble gases, so the 1s strip is split in two single cells
    strips = [(x, 1), (X0 + 17 * W, 1)] if n == 1 else [(x, size)]
    for sx, m in strips:
        fig.rect(sx, y, m * W, H, fill=TINT[l], stroke=PAPER, width=1.5)
        if m > 1:
            grid = "".join(f"M{sx + k * W:.1f} {y:.1f}v{H}" for k in range(1, m))
            fig.raw(f'<path d="{grid}" stroke="{PAPER}"/>')
    for k in range(size):
        cx = x + k * W
        if z in EXCEPTIONS:
            fig.text(cx + W / 2, y + 19.5, EXCEPTIONS[z], 13, INK, italic=True)
        z += 1
    tag = f"{n}{'spdf'[l]}"
    at = {0: 0, 1: 2, 2: 1, 3: 10}[l]
    fig.text(x + (at + 0.5) * W, y + 20, tag, 15, COLOR[l], weight="bold")
    if n == 1:
        fig.text(X0 + 17.5 * W, y + 20, tag, 15, COLOR[l], weight="bold")

for p in range(1, 8):
    fig.text(X0 - 12, Y0 + (p - 0.5) * H + 5, str(p), 13)
for r, p in ((7.6, 6), (8.6, 7)):
    fig.text(X0 + 2 * W - 12, Y0 + (r + 0.5) * H + 5, str(p), 13)
fig.text(32, Y0 - 8, "Period", 13)
for g in list(range(1, 19)):
    y = Y0 - 8 if g in (1, 18) else Y0 + H - 8 if g == 2 or g > 12 else Y0 + 3 * H - 8
    fig.text(X0 + (g - 0.5) * W, y, str(g), 13)
fig.text(X0 + 7 * W, Y0 - 8, "Group numbers above the columns", 13)
fig.text(X0 + 2 * W, 382, "Symbols in italics: atoms whose ground state departs from the n + l rule", 13, anchor="start")
fig.save(__file__)
