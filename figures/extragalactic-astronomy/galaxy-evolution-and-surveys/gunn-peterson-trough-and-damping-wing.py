"""Transmission of intergalactic gas near the Lyman-alpha line of a source at redshift 7.

Blueward of the line even a trace of neutral gas absorbs everything. Redward, the damping wing gives
tau = x * V / (v + v_b), with V = 907 km/s from the page's formula, x the neutral fraction and v_b
the Hubble velocity across an ionized bubble around the source.
Used by extragalactic-astronomy/galaxy-evolution-and-surveys/observations-of-cosmic-reionization.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
import numpy as np
from diagram import Diagram, INK, RED, BLUE, GREEN, PALE

V = 907
VB = 67.4 * np.sqrt(0.31 * 8 ** 3 + 0.69)          # km/s across 1 proper Mpc at z = 7
print("bubble edge at", round(VB), "km/s")
d = Diagram(720, 330)
m = d.axes(60, 265, 630, 205, [((v + 1000) / 5000, f"{v:+d}" if v else "0") for v in range(-1000, 4001, 1000)],
           [(t / 1.05, s) for t, s in ((0, "0"), (.5, "0.5"), (1, "1"))],
           "velocity offset from the Lyman-alpha line of the source (km/s)", "Transmitted fraction")
p = lambda v, t: m((v + 1000) / 5000, t / 1.05)
x0, y0 = p(-1000, 1)
x1, y1 = p(0, 0)
d.box(x0, y0, x1 - x0, y1 - y0, fill=PALE["grey"], stroke="none")
d.text((x0 + x1) / 2, 135, "Gunn-Peterson", size=13)
d.text((x0 + x1) / 2, 153, "trough", size=13)
v = np.concatenate([np.linspace(1, 200, 12), np.linspace(260, 4000, 40)])
for x, vb, col, dash in ((1e-3, 0, GREEN, "3 4"), (1, VB, BLUE, "8 5"), (1, 0, RED, None)):
    d.line([p(-1000, 0), p(0, 0)] + [p(a, np.exp(-x * V / (a + vb))) for a in v], color=col, lw=2.2, dash=dash)
d.text(*p(2300, .955), "neutral fraction 0.001", size=13)
d.text(*p(1050, .78), "neutral, 1 Mpc bubble", size=13)
d.text(*p(2100, .42), "neutral up to the source", size=13)
d.save(__file__)
