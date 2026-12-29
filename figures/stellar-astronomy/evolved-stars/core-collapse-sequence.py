"""Core-collapse supernova in four stages: the layered pre-supernova star with its iron core,
the collapse of the core, the bounce that launches a shock which stalls, and the revival of the
shock by neutrino heating. Used by content/stellar-astronomy/evolved-stars/core-collapse-supernovae.md.
Not to scale."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(780, 360)
cy = 160
# panel 1: onion
x1 = 105
for r, fill, lab in [(94, PALE["blue"], "H"), (78, PALE["green"], "He"), (62, PALE["ochre"], "C, O"),
                     (46, "#f6efe2", "O, Ne, Mg"), (30, PALE["grey"], "Si, S"), (14, PALE["red"], "")]:
    d.node(x1, cy, r=r, fill=fill)
d.text(x1, cy, "Fe", size=12, bold=True)
d.text(x1, cy - 86, "H", size=12); d.text(x1, cy - 70, "He", size=12)
d.text(x1, cy - 54, "C, O", size=12); d.text(x1, cy - 38, "O, Ne", size=12)
d.text(x1, cy - 22, "Si", size=12)
d.text(x1, 285, "1. iron core reaches", size=13); d.text(x1, 303, "its mass limit", size=13)

# panel 2: collapse
x2 = 300
d.node(x2, cy, r=45, fill=PALE["red"], dash=None)
for a in range(0, 360, 45):
    import math
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    d.line([(x2 + 78 * c, cy + 78 * s), (x2 + 50 * c, cy + 50 * s)], color=RED, arrow=True)
d.text(x2, 285, "2. electron capture: core", size=13); d.text(x2, 303, "falls in, < 1 second", size=13)

# panel 3: bounce, stalled shock
x3 = 490
d.node(x3, cy, r=60, fill="none", stroke=INK, lw=2.5)
d.node(x3, cy, r=12, fill=GREY)
d.text(x3, cy - 108, "stalled shock", size=12)
for a in range(0, 360, 60):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    d.line([(x3 + 90 * c, cy + 90 * s), (x3 + 66 * c, cy + 66 * s)], color=RED, arrow=True)
d.text(x3, 285, "3. bounce on nuclear matter;", size=13); d.text(x3, 303, "infall stalls the shock", size=13)

# panel 4: neutrino revival
x4 = 680
d.node(x4, cy, r=70, fill="none", stroke=INK, lw=2.5)
d.node(x4, cy, r=12, fill=GREY)
for a in range(15, 360, 45):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    d.line([(x4 + 16 * c, cy + 16 * s), (x4 + 50 * c, cy + 50 * s)], color=BLUE, arrow=True, dash="4 3")
d.text(x4, cy - 88, "revived shock", size=12)
d.text(x4, 285, "4. neutrinos heat the gas", size=13); d.text(x4, 303, "behind the shock", size=13)
d.text(390, 338, "solid red arrows: infalling matter;  dashed blue arrows: neutrinos;  grey disc: proto-neutron star",
       size=12, color=GREY)
d.save(__file__)
