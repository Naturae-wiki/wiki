"""Schematic evolutionary track of a star of about one solar mass on the Hertzsprung-Russell diagram:
main-sequence turnoff, subgiant branch, red giant branch with the first dredge-up and the bump, the tip
at about 2000-2500 L_sun where the helium flash happens, and the jump to core helium burning.
Positions are schematic. Used by content/stellar-astronomy/evolved-stars/red-giant-branch.md."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

d = Diagram(660, 420)
X0, Y0, W, H = 90, 360, 520, 320
def P(T, logL):                      # temperature axis reversed, 7000 K left to 3000 K right
    u = (math.log10(7000) - math.log10(T)) / (math.log10(7000) - math.log10(3000))
    return (X0 + u * W, Y0 - (logL + 0.5) / 4.5 * H)
d.axes(X0, Y0, W, H, [((math.log10(7000) - math.log10(t)) / math.log10(7000 / 3000), f"{t} K")
                      for t in (7000, 6000, 5000, 4000, 3000)],
       [((l + 0.5) / 4.5, f"{10 ** l:g}") for l in (0, 1, 2, 3, 4)],
       xlabel="surface temperature (hotter to the left)", ylabel="luminosity (L_sun)")
ms = [P(6200, -0.3), P(5900, 0.0), P(5800, 0.25)]
sg = [P(5800, 0.25), P(5000, 0.45), P(4800, 0.55)]
rgb = [P(4800, 0.55), P(4500, 1.2), P(4300, 1.6), P(4100, 2.4), P(3900, 3.0), P(3700, 3.37)]
d.line(ms, color=GREY, lw=3)
d.line(sg, color=BLUE, lw=3)
d.line(rgb, color=RED, lw=3)
d.line([P(3700, 3.37), P(4600, 1.75)], color=INK, lw=1.5, arrow=True, dash="6 4")
for (T, l), s, dx, anc in [((5900, 0.0), "main sequence", 12, "start"), ((5000, 0.45), "subgiant branch", 12, "start"),
                           ((4500, 1.2), "first dredge-up", 14, "start"), ((4300, 1.6), "RGB bump", 14, "start"),
                           ((4600, 1.75), "core helium burning (red clump)", -14, "end"),
                           ((3700, 3.37), "tip: helium flash", -12, "end")]:
    x, y = P(T, l)
    d.node(x, y, r=5, fill="#ffffff")
    d.text(x + dx, y, s, size=13, anchor=anc)
d.text(*P(3950, 2.25), "red giant branch", size=13, anchor="start", color=RED)
d.save(__file__)
