"""Lithium-ion cell during discharge, and specific energies of two rechargeable cells: value for the
reactants alone (calculated) and range of finished cells (Wikipedia, Lead-acid and Lithium-ion battery).

Used by physical-chemistry/electrochemistry/batteries. Schematic, not to scale.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

AH = 96485.33212 / 3600                                   # A h per mole of electrons
lead = 2 * AH / (207.2 + 239.198 + 2 * 98.072) * 1000 * 2.04
lithium = AH / (2 * 97.871 + 72.066) * 1000 * 3.7           # half of the lithium of LiCoO2 is used
fig = Svg(660, 410)

fig.rect(130, 130, 160, 200, "#eef1ea", "none", 0)
fig.rect(28, 130, 12, 200, "#d08a5e", INK, 1.2)
fig.rect(380, 130, 12, 200, "#b9bcc0", INK, 1.2)
for k in range(5):
    y = 142 + 44 * k
    fig.line(42, y, 130, y, INK, 3)
    fig.rect(290, y - 5, 88, 10, "#d9c9b0", INK, 1.2)
for k in range(4):
    for j in range(3 if k % 2 else 2):
        fig.circle(60 + 27 * j, 164 + 44 * k, 6, BLUE, BLUE)
    for j in range(2):
        fig.circle(318 + 32 * j, 164 + 44 * k, 6, BLUE, BLUE)
fig.line(210, 130, 210, 330, OCHRE, 3, "7 5")
fig.text(210, 122, "separator", 13, OCHRE)
for k in (0, 2):
    fig.circle(156, 164 + 44 * k, 6, BLUE, BLUE)
    fig.arrow(166, 164 + 44 * k, 258, 164 + 44 * k, BLUE, 2)
fig.text(172, 214, "Li^+", 15, BLUE)
fig.path([(34, 130), (34, 62), (170, 62)], INK, 2)
fig.path([(250, 62), (386, 62), (386, 130)], INK, 2)
fig.rect(170, 42, 80, 40, "#ffffff", INK, 2, 4)
fig.text(210, 67, "device", 14)
for x in (70, 290):
    fig.arrow(x, 48, x + 60, 48, RED, 2.2)
    fig.text(x + 30, 38, "e^−", 14, RED)
fig.text(18, 122, "−", 20, weight="bold")
fig.text(404, 122, "+", 20, weight="bold")
fig.text(84, 354, "graphite, Li_xC_6", 14)
fig.text(332, 354, "cobalt oxide, Li_{1−x}CoO_2", 14)
fig.text(84, 376, "oxidation", 14, weight="bold")
fig.text(332, 376, "reduction", 14, weight="bold")
fig.text(170, 312, "electrolyte", 13)

Y0 = 330
h = lambda e: e * 0.62
fig.text(550, 38, "Specific energy, W h/kg", 14, weight="bold")
fig.line(444, Y0, 654, Y0)
for x, theory, lo, hi, name in ((458, lead, 35, 40, "lead-acid"), (560, lithium, 160, 300, "lithium-ion")):
    fig.rect(x, Y0 - h(theory), 34, h(theory), "#e6dfd0", INK, 1.5)
    fig.text(x + 17, Y0 - h(theory) - 7, f"{round(theory, -1):.0f}", 13)
    fig.rect(x + 42, Y0 - h(hi), 34, h(hi), "none", BLUE, 1.5)
    fig.rect(x + 42, Y0 - h(lo), 34, h(lo), BLUE, BLUE, 1.5)
    fig.text(x + 40, Y0 - h(hi) - 7, f"{lo}–{hi}", 13, BLUE, "start")
    fig.text(x + 38, Y0 + 22, name, 14)
fig.rect(446, 362, 12, 12, "#e6dfd0", INK, 1.2)
fig.text(464, 373, "reactants only, calculated", 13, anchor="start")
fig.rect(446, 384, 12, 12, BLUE, BLUE, 1.2)
fig.text(464, 395, "finished cells", 13, BLUE, "start")
fig.save(__file__)
