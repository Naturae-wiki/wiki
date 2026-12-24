"""Pressure flow between a source and a sink with the potentials of the worked example (MPa).
Used by content/botany/plant-physiology/phloem-transport.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

RT = 8.314 * 298 / 1000          # MPa per mol/L
fmt = lambda v: f"{v:+.2f}".replace("-", "−")
fig = Svg(660, 400, font=14)
fig.text(170, 26, "Xylem", weight="bold", color=BLUE)
fig.text(360, 26, "Sieve tube", weight="bold", color=RED)
fig.rect(120, 40, 100, 330, "#e9f0f5", BLUE)
fig.rect(300, 40, 120, 330, "#f7ebe6", RED)
for y in (150, 205, 260):        # sieve plates, with pores
    for x in range(300, 420, 24):
        fig.line(x + 4, y, x + 18, y, RED, 3)
for y, name, conc, psi in ((95, "SOURCE", 0.8, -0.8), (315, "SINK", 0.4, -0.2)):
    s = -RT * conc
    fig.text(170, y + 5, "Ψ = " + fmt(psi), color=BLUE)
    fig.text(360, y - 24, f"{conc} mol/L", 13)
    fig.text(360, y - 4, "Ψ_s = " + fmt(s), 13)
    fig.text(360, y + 18, "Ψ_p = " + fmt(psi - s), 14, RED, weight="bold")
    fig.text(545, y - 22, name, weight="bold")
fig.arrow(222, 125, 298, 125, BLUE, 2.4)
fig.text(260, 115, "water", 13, BLUE)
fig.arrow(298, 350, 222, 350, BLUE, 2.4)
fig.text(260, 340, "water", 13, BLUE)
fig.arrow(500, 95, 424, 95, OCHRE, 2.4)
fig.text(508, 100, "sugar loaded", anchor="start")
fig.arrow(424, 315, 500, 315, OCHRE, 2.4)
fig.text(508, 320, "sugar unloaded", anchor="start")
fig.arrow(360, 163, 360, 195, RED, 3)
fig.arrow(360, 215, 360, 250, RED, 3)
fig.text(435, 210, "bulk flow of sap", color=RED, anchor="start")
fig.arrow(170, 270, 170, 140, BLUE, 3)
fig.text(110, 205, "sap rises", color=BLUE, anchor="end")
fig.text(330, 392, "potentials in MPa", 13)
fig.save(__file__)
