"""Computed toy model of redshift-space distortions. 110 galaxies in a cluster (radius 1 Mpc, line-of-sight velocity
dispersion 800 km/s), 100 in a shell of radius 20 Mpc and 130 in the field fall towards the centre with the linear law
v = -(1/3) f H r D(r), f = 0.5, D = 2 (20 Mpc / r)^2. H = 70 km/s/Mpc. Left: true positions; right: line-of-sight
coordinate shifted by v_los / H. Used by
content/extragalactic-astronomy/galaxy-evolution-and-surveys/galaxy-redshift-surveys.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE
import numpy as np

rng = np.random.default_rng(5)
core = rng.normal(0, 1, (110, 2))
ang = np.arange(100) * 2 * np.pi / 100
rad = 20 + rng.normal(0, .5, 100)
shell = np.c_[rad * np.cos(ang), rad * np.sin(ang)]
field = rng.uniform(-40, 40, (400, 2))
field = field[np.hypot(*field.T) > 23][:130]
def shift(p):                         # displacement along the line of sight (y) in Mpc
    r = np.hypot(*p.T)
    return -p[:, 1] * .5 / 3 * 2 * (20 / r)**2
moved = [np.c_[core[:, 0], core[:, 1] + rng.normal(0, 800 / 70, 110)],
         np.c_[shell[:, 0], shell[:, 1] + shift(shell)], np.c_[field[:, 0], field[:, 1] + shift(field)]]

d = Diagram(760, 440)
S = 310 / 80
for x0, title, sets in ((60, "true positions", [core, shell, field]), (420, "positions from redshifts", moved)):
    cx, cy = x0 + 155, 215
    d.box(x0, 60, 310, 310, stroke=GREY, lw=1)
    d.text(cx, 38, title, 15, bold=True)
    for p, c, w in zip(sets, (RED, BLUE, GREY), (3.4, 5, 3)):
        path = "".join(f"M{cx + S * a:.1f} {cy - S * b:.1f}h0" for a, b in p if abs(a) < 39.5 and abs(b) < 39.5)
        d.shapes.append(f'<path d="{path}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" fill="none"/>')
    for m in (-40, -20, 0, 20, 40):
        d.line([(cx + S * m, 370), (cx + S * m, 375)], INK, 1)
        d.text(cx + S * m, 386, str(m).replace("-", "−"), 12)
        d.line([(x0 - 5, cy - S * m), (x0, cy - S * m)], INK, 1)
        d.text(x0 - 8, cy - S * m, str(m).replace("-", "−"), 12, anchor="end")
    d.text(cx, 406, "across the line of sight (Mpc)", 13)
d.line([(748, 90), (748, 340)], INK, 1.5, arrow=True)
d.text(752, 428, "arrow: towards the observer", 13, anchor="end")
d.save(__file__)
