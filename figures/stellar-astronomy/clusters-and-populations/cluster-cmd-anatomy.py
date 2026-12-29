"""Schematic colour-magnitude diagram of an old star cluster, with each sequence labelled:
lower main sequence, binary sequence, turnoff, subgiant branch, red giant branch, horizontal
branch, red clump position, asymptotic giant branch, blue stragglers and white dwarfs.
Used by content/stellar-astronomy/clusters-and-populations/cluster-colour-magnitude-diagrams.md.
Shapes are schematic (not fitted to a real cluster)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(680, 520)
X0, Y0, W, H = 90, 450, 540, 400          # axes origin (lower left) and size
c0, c1, m0, m1 = -0.4, 1.8, 16.0, -4.0    # colour range, magnitude range (bottom, top)
P = lambda c, m: (X0 + (c - c0) / (c1 - c0) * W, Y0 - (m - m0) / (m1 - m0) * H)
xt = [((c - c0) / (c1 - c0), f"{c:.1f}") for c in (-0.4, 0.0, 0.4, 0.8, 1.2, 1.6)]
yt = [((m - m0) / (m1 - m0), f"{m:.0f}") for m in (16, 12, 8, 4, 0, -4)]
d.axes(X0, Y0, W, H, xt, yt, xlabel="colour index B − V (redder to the right)",
       ylabel="absolute magnitude M_V (brighter upwards)")

ms = [(1.55, 11.0), (1.4, 9.6), (1.2, 8.1), (1.0, 6.9), (0.8, 5.8), (0.62, 4.6), (0.55, 4.0)]
d.line([P(*q) for q in ms], color=INK, lw=3)
d.line([P(c, m - 0.75) for c, m in ms[:-1]], color=GREY, lw=1.5, dash="5 4")
sg = [(0.55, 4.0), (0.6, 3.5), (0.75, 3.3), (0.9, 3.1)]
d.line([P(*q) for q in sg], color=INK, lw=3)
rgb = [(0.9, 3.1), (0.95, 2.4), (1.03, 1.2), (1.15, -0.2), (1.32, -1.5), (1.55, -2.6)]
d.line([P(*q) for q in rgb], color=RED, lw=3)
agb = [(0.78, 0.5), (0.9, -0.3), (1.05, -1.3), (1.25, -2.3)]
d.line([P(*q) for q in agb], color=OCHRE, lw=2, dash="7 3")
hb = [(-0.15, 1.4), (0.0, 0.85), (0.2, 0.65), (0.45, 0.6), (0.7, 0.55)]
d.line([P(*q) for q in hb], color=BLUE, lw=3)
wd = [(-0.25, 10.5), (0.0, 11.8), (0.3, 13.2), (0.6, 14.8)]
d.line([P(*q) for q in wd], color=GREEN, lw=3)
cx, cy = P(1.0, 0.6)
d.shapes.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="16" ry="7" fill="{PALE["red"]}" stroke="{RED}" stroke-dasharray="3 2"/>')
for c, m in [(0.35, 3.0), (0.25, 2.3), (0.42, 3.4), (0.3, 2.7)]:
    d.node(*P(c, m), r=3.5, fill=INK)

lab = [((1.12, 9.3), "lower main sequence", "end", INK),
       ((0.95, 5.1), "unresolved binaries", "start", GREY),
       ((0.47, 4.3), "turnoff", "end", INK),
       ((0.92, 3.8), "subgiant branch", "start", INK),
       ((1.3, 2.2), "red giant branch", "start", RED),
       ((0.62, -1.4), "asymptotic giant branch", "end", OCHRE),
       ((-0.32, 0.2), "horizontal branch", "start", BLUE),
       ((1.15, 0.85), "red clump", "start", RED),
       ((0.2, 1.9), "blue stragglers", "end", INK),
       ((0.45, 12.8), "white dwarfs", "start", GREEN)]
for (c, m), s, a, col in lab:
    d.text(*P(c, m), s, size=13, anchor=a, color=col)
d.text(630, 60, "schematic, old cluster", size=12, anchor="end", color=GREY, italic=True)
d.save(__file__)
