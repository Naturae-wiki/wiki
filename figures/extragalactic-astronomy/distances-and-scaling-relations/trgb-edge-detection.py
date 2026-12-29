"""Simulated halo stars of a galaxy whose red giant branch tip lies at I = 25.35: colour-magnitude diagram,
star counts in 0.05 mag bins and the noise-weighted Sobel response. Same simulation as the code on the page
content/extragalactic-astronomy/distances-and-scaling-relations/tip-of-the-red-giant-branch-distances.md
(the colours are added here, for the drawing only; one star in five is drawn)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE
import numpy as np

rng = np.random.default_rng(1)
tip, slope = 25.35, 0.3
u = rng.random(6000)
rgb = tip + np.log10(1 + u * (10**(slope * 1.5) - 1)) / slope
agb = rng.uniform(tip - 1, tip + 1.5, 600)
true = np.concatenate([rgb, agb])
mag = true + rng.normal(0, 0.04, 6600)
counts, edges = np.histogram(mag, bins=np.arange(24.4, 26.6, 0.05))
centres = (edges[1:] + edges[:-1]) / 2
sobel = (counts[2:] - counts[:-2]) / np.sqrt(counts[2:] + counts[:-2])

r2 = np.random.default_rng(2)
colour = 1.58 - 0.26 * (true - tip) + 0.05 * (true - tip)**2 + r2.normal(0, 0.09, 6600)

d = Diagram(760, 430)
Y0, H, M0, M1 = 360, 310, 24.4, 26.5
y = lambda m: Y0 - H * (M1 - m) / (M1 - M0)
ticks = [((M1 - m) / (M1 - M0), f"{m:.1f}") for m in (24.5, 25, 25.5, 26, 26.5)]
none = [(p, "") for p, _ in ticks]
d.axes(60, Y0, 270, H, [((c - 0.8) / 1.4, f"{c:.1f}") for c in (1.0, 1.4, 1.8, 2.2)], ticks, "colour V − I", "apparent magnitude I")
d.axes(375, Y0, 180, H, [(c / 400, str(c)) for c in (0, 200, 400)], none, "stars per bin", "")
d.axes(585, Y0, 145, H, [((s + 5) / 20, str(s).replace("-", "−")) for s in (-5, 0, 5, 10, 15)], none, "edge response", "")

pts = "".join(f"M{60 + 270 * (c - .8) / 1.4:.0f} {y(m):.0f}h0" for c, m in list(zip(colour, mag))[::5] if M0 < m < M1 and .8 < c < 2.2)
d.shapes.append(f'<path d="{pts}" stroke="{INK}" stroke-width="2.4" stroke-linecap="round" fill="none"/>')
steps = [(375, y(edges[0]))]
for c, a, b in zip(counts, edges[:-1], edges[1:]):
    if b <= M1 + .001:
        steps += [(375 + 180 * c / 400, y(a)), (375 + 180 * c / 400, y(b))]
d.line(steps, BLUE, 2)
sx = lambda s: 585 + 145 * (s + 5) / 20
d.line([(sx(0), y(M1)), (sx(0), y(M0))], GREY, 1, dash="3 3")
d.line([(sx(s), y(m)) for s, m in zip(sobel, centres[1:-1]) if m < M1], GREEN, 2)
d.line([(60, y(tip)), (730, y(tip))], RED, 1.5, dash="7 4")
d.text(68, y(tip) - 11, "tip, I = 25.35", 13, RED, "start")
d.text(68, 75, "asymptotic giants", 13, INK, "start")
d.text(322, 330, "red giant branch", 13, INK, "end")
d.text(465, 24, "luminosity function", 14, bold=True)
d.text(657, 24, "Sobel filter", 14, bold=True)
d.text(225, 24, "stars", 14, bold=True)
d.save(__file__)
print(max(counts), max(sobel), min(sobel))
