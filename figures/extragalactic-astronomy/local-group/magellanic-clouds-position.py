"""The Milky Way disc edge-on and the two Magellanic Clouds to scale, in the Galactocentric y-z plane.
Positions from Lucchini (2024). Used by the page magellanic-clouds."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, OCHRE, GREY, PALE

L, S = (-41.4, -27.3), (-37.6, -44.1)     # (y, z) in kpc; x = -1.4 and +15.2
s = 7.5
d = Diagram(640, 460)
P = lambda y, z: (460 + y * s, 70 - z * s)
o, l, m = P(0, 0), P(*L), P(*S)
d.shapes.append(f'<ellipse cx="{o[0]}" cy="{o[1]}" rx="{15 * s}" ry="4" fill="{PALE["blue"]}" stroke="{BLUE}" stroke-width="1.5"/>')
d.shapes.append(f'<ellipse cx="{o[0]}" cy="{o[1]}" rx="14" ry="9" fill="{BLUE}"/>')
d.line([o, l], GREY, 1.3, dash="5 4"); d.line([o, m], GREY, 1.3, dash="5 4"); d.line([l, m], OCHRE, 1.8)
d.node(*l, r=15, fill=RED, stroke=RED); d.node(*m, r=9, fill=OCHRE, stroke=OCHRE)
d.text(o[0], o[1] - 30, "Milky Way, disc seen edge-on", 14, BLUE, bold=True)
d.text(l[0] - 24, l[1] - 8, "Large Cloud", 14, RED, "end", bold=True)
d.text(m[0] + 14, m[1] + 22, "Small Cloud", 14, OCHRE, "start", bold=True)
d.text(285, 150, "50 kpc", 14, anchor="end")
d.text(330, 275, "60 kpc", 14, anchor="start")
d.text((l[0] + m[0]) / 2 - 16, (l[1] + m[1]) / 2 + 6, "24 kpc", 14, anchor="end")
d.line([(470, 420), (470 + 20 * s, 420)], INK, 2)
d.text(470 + 10 * s, 404, "20 kpc", 13)
d.save(__file__)
