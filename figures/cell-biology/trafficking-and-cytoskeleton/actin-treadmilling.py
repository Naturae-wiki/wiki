"""Actin filament: elongation rate of each end against free monomer concentration (left) and a
treadmilling filament at three times (right).

Left: J = k+ C - k- for each end; barbed end 11.6 per uM per s and 1.4 per s, pointed end 1.3 and 0.8
(rabbit muscle ATP-actin, Pollard, J. Cell Biol. 103, 2747, 1986). Right: schematic, ten subunits, four exchanged between pictures.
Used by content/cell-biology/trafficking-and-cytoskeleton/actin-filaments.md.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

KB, MB, KP, MP = 11.6, 1.4, 1.3, 0.8
CSS = (MB + MP) / (KB + KP)
J = KB * CSS - MB
fig = Svg(660, 350, font=13)

# left: rates
X0, X1, Y0, Y1, CMAX, JMIN, JMAX = 62, 312, 290, 56, 0.72, -1.8, 2.0
px = lambda c: X0 + (X1 - X0) * c / CMAX
py = lambda j: Y0 + (Y1 - Y0) * (j - JMIN) / (JMAX - JMIN)
fig.text(187, 24, "Rate at each end", weight="bold")
fig.line(X0, Y0, X0, Y1)
fig.line(X0, py(0), X1, py(0), width=1.2)
for j in (-1, 0, 1, 2):
    fig.line(X0 - 5, py(j), X0, py(j))
    fig.text(X0 - 9, py(j) + 4, str(j).replace("-", "−"), anchor="end")
fig.line(X0, Y0, X1, Y0)
for c in (0, 0.2, 0.4, 0.6):
    fig.line(px(c), Y0, px(c), Y0 + 5)
    fig.text(px(c), Y0 + 19, f"{c:g}")
fig.text(187, Y0 + 40, "free ATP-actin (µM)")
fig.text(X0 - 8, 44, "subunits per second", anchor="start")
top = (JMAX + MB) / KB
fig.path([(px(0), py(-MB)), (px(top), py(JMAX))], RED, 2.6)
fig.path([(px(0), py(-MP)), (px(CMAX), py(KP * CMAX - MP))], BLUE, 2.6, dash="7 4")
fig.text(px(0.27), py(1.35), "barbed", color=RED, anchor="start", weight="bold")
fig.text(px(0.44), py(-0.62), "pointed", color=BLUE, anchor="start", weight="bold")
fig.arrow(px(CSS), py(0), px(CSS), py(J), OCHRE, 2)
fig.arrow(px(CSS), py(0), px(CSS), py(-J), OCHRE, 2)
fig.line(px(CSS), py(-J) + 4, px(CSS), Y0, OCHRE, 1.2, dash="3 3")
fig.text(px(CSS) + 7, Y0 - 12, f"steady state, {CSS:.2f} µM", color=OCHRE, anchor="start")

# right: treadmilling
fig.text(500, 24, "Treadmilling at steady state", weight="bold")
R, N, BX = 9, 10, 372
mark = 8
for t, y in enumerate((92, 182, 272)):
    shift = 4 * t                       # subunits gained on the right and lost on the left
    for n in range(shift, shift + N):
        old = n < N
        x = BX + 14.8 * n
        yy = y + (5 if n % 2 else -5)
        if n == mark:
            fig.circle(x, yy, R, fill=INK)
        elif old:
            fig.circle(x, yy, R, fill="#cfdde7", stroke=BLUE)
        else:
            fig.circle(x, yy, R, fill="#ffffff", stroke=RED, width=2.4)
    fig.text(352, y - 26, ("start", "4 subunits later", "8 subunits later")[t], anchor="start")
    fig.text(BX + 14.8 * shift - 24, y + 5, "−")
    fig.text(BX + 14.8 * (shift + N - 1) + 24, y + 5, "+")
fig.text(352, 312, "−: pointed end;  +: barbed end", anchor="start")
fig.text(352, 333, "black: one marked subunit, fixed in space", anchor="start")
fig.save(__file__)
