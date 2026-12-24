"""Gibbs energy levels of a one-substrate reaction without and with an enzyme, at 298.15 K,
from k_0 = 1e-7 1/s, K_S = 1e-4 and k_cat = 100 1/s with the Eyring equation. Left: an enzyme that
binds the transition state best. Right: one that binds substrate and transition state equally.

Used by content/biochemistry/enzymes/enzyme-catalysis.md
"""
import sys
from math import log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

fig = Svg(660, 370)
T = 298.15
RT = 8.314462618e-3 * T
KT = 1.380649e-23 * T / 6.62607015e-34
G0 = RT * log(KT / 1e-7)            # uncatalysed barrier
ES = RT * log(1e-4)                 # E + S -> ES, standard state 1 mol/L
GOOD = ES + RT * log(KT / 100)      # bound transition state, k_cat = 100 1/s
BAD = ES + G0                       # both states stabilised by the same amount


def panel(x0, title, ts):
    def y(g):
        return 275 - 1.75 * g
    fig.text(x0 + 135, 20, title, 15, weight="bold")
    fig.arrow(x0, 335, x0, 40)
    fig.arrow(x0, 335, x0 + 285, 335)
    for g in (0, 50, 100):
        fig.line(x0 - 4, y(g), x0, y(g))
        fig.text(x0 - 7, y(g) + 5, str(g), 13, anchor="end")
    fig.text(x0 + 142, 357, "reaction coordinate", 13)
    fig.line(x0 + 10, y(0), x0 + 60, y(0), INK, 3)
    fig.text(x0 + 35, y(0) - 9, "E + S", 13)
    fig.line(x0 + 60, y(0), x0 + 175, y(G0), RED, 1.4, "5 4")
    fig.line(x0 + 175, y(G0), x0 + 235, y(G0), RED, 3)
    fig.text(x0 + 205, y(G0) - 9, "E + S^‡", 13, RED)
    fig.line(x0 + 60, y(0), x0 + 90, y(ES), BLUE, 1.4)
    fig.line(x0 + 90, y(ES), x0 + 140, y(ES), BLUE, 3)
    fig.text(x0 + 115, y(ES) + 17, "ES", 13, BLUE)
    fig.line(x0 + 140, y(ES), x0 + 175, y(ts), BLUE, 1.4)
    fig.line(x0 + 175, y(ts), x0 + 235, y(ts), BLUE, 3)
    fig.text(x0 + 205, y(ts) + 17, "ES^‡", 13, BLUE)
    fig.line(x0 + 140, y(ES), x0 + 262, y(ES), BLUE, 1, "2 3")
    fig.line(x0 + 235, y(ts), x0 + 262, y(ts), BLUE, 1, "2 3")
    fig.arrow(x0 + 256, y(ES), x0 + 256, y(ts), GREEN, 1.8)
    fig.text(x0 + 262, (y(ES) + y(ts)) / 2 + 5, f"{ts - ES:.0f}", 14, GREEN, "start", weight="bold")


panel(50, "Transition state bound best", GOOD)
panel(370, "Both bound equally", BAD)
fig.raw(f'<text transform="translate(14 190) rotate(-90)" font-size="13" text-anchor="middle" fill="{INK}">'
        'standard Gibbs energy / (kJ/mol)</text>')
fig.save(__file__)
