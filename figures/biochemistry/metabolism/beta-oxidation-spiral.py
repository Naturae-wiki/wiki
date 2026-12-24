"""The four reactions of one round of beta-oxidation, with condensed formulas; the shortened
acyl-CoA re-enters at the first reaction.

Used by content/biochemistry/metabolism/fatty-acid-metabolism.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

fig = Svg(660, 400)
XL, XR, YT, YM, YB = 165, 495, 70, 215, 340


def species(x, y, formula, name, color=INK):
    fig.text(x, y, formula, 15, INK, weight="bold")
    fig.text(x, y + 21, name, 13, color)


species(XL, YT, "R–CH_2–CH_2–CO–SCoA", "acyl-CoA, n carbons", BLUE)
species(XR, YT, "R–CH=CH–CO–SCoA", "trans-enoyl-CoA", BLUE)
species(XR, YM, "R–CH(OH)–CH_2–CO–SCoA", "3-hydroxyacyl-CoA", BLUE)
species(XR, YB, "R–CO–CH_2–CO–SCoA", "3-oxoacyl-CoA", BLUE)
species(XL, YM, "R–CO–SCoA", "acyl-CoA, n − 2 carbons", BLUE)
species(XL, YB, "CH_3–CO–SCoA", "acetyl-CoA, to the citric acid cycle", BLUE)

fig.arrow(272, YT - 5, 402, YT - 5, RED, 2)
fig.text(337, YT - 32, "1 oxidation", 14, RED, weight="bold")
fig.text(337, YT - 14, "FAD → FADH_2", 13, OCHRE)
fig.arrow(XR, YT + 32, XR, YM - 20, RED, 2)
fig.text(XR + 12, YT + 70, "2 hydration", 14, RED, "start", "bold")
fig.text(XR + 12, YT + 89, "+ H_2O", 13, OCHRE, "start")
fig.arrow(XR, YM + 32, XR, YB - 20, RED, 2)
fig.text(XR + 12, YM + 60, "3 oxidation", 14, RED, "start", "bold")
fig.text(XR + 12, YM + 79, "NAD^+ → NADH", 13, OCHRE, "start")
fig.arrow(402, YB - 14, 236, YM + 26, RED, 2)
fig.arrow(402, YB - 5, 228, YB - 5, RED, 2)
fig.text(345, YM + 40, "4 cleavage", 14, RED, "start", "bold")
fig.text(345, YM + 59, "+ CoA–SH", 13, OCHRE, "start")
fig.arrow(XL, YM - 20, XL, YT + 32, INK, 2, "7 4")
fig.text(XL - 12, YT + 80, "next round", 14, INK, "end")
fig.save(__file__)
